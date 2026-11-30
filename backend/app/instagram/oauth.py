"""Instagram OAuth 2.0 — Meta's Instagram API with Unified Login.

The permissions belong to the Meta login configuration identified by
``config_id``. Unified Login rejects legacy ``scope`` parameters and returns
a Business Integration System User access token rather than a Facebook user
or Page access token.

Mirrors app/calendar/oauth.py's signed-state shape, with two additions
Calendar's own flow doesn't need:
  - Single-use enforcement (app/models.py::InstagramOAuthAttempt) —
    Calendar's verify_state() only checks signature + age, never reuse.
  - Multi-account discovery — Calendar has exactly one calendar to connect;
    Instagram's callback can find more than one eligible Page, so "return
    structured choices, don't auto-select" needs a bridge from callback to
    a later finalize call (see store_pending_choices/get_pending_attempt).
"""

from __future__ import annotations

import hashlib
import hmac
import secrets
import time
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode

import httpx
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.calendar.security import decrypt_token, encrypt_token
from app.core.config import settings
from app.instagram.errors import (
    InstagramAuthError,
    InstagramNotConfiguredError,
    InstagramOAuthStateError,
)
from app.models import InstagramOAuthAttempt

STATE_MAX_AGE_SECONDS = 600

def _require_configured() -> None:
    if not (
        settings.instagram_app_id
        and settings.instagram_app_secret
        and settings.instagram_oauth_redirect_uri
        and settings.instagram_login_config_id
    ):
        raise InstagramNotConfiguredError(
            "Instagram OAuth settings are incomplete"
        )
    if not settings.calendar_encryption_key:
        raise InstagramNotConfiguredError("CALENDAR_ENCRYPTION_KEY is not set")


def _sign(payload: str) -> str:
    key = settings.calendar_encryption_key.encode()
    return hmac.new(key, payload.encode(), hashlib.sha256).hexdigest()


def _new_signed_state(business_id: uuid.UUID) -> str:
    # "instagram:" prefix + a random nonce: the prefix stops a
    # Calendar-issued state (same key, same HMAC scheme, app/calendar/
    # oauth.py) from ever verifying here by accident; the nonce guarantees
    # uniqueness even for two connect attempts by the same business in the
    # same second, which Calendar's own (business_id:timestamp) payload
    # doesn't guarantee — not a problem for Calendar since it never tracks
    # single-use, but this state is also a DB unique key (see
    # verify_and_consume_state).
    payload = f"instagram:{business_id}:{int(time.time())}:{secrets.token_hex(16)}"
    return f"{payload}:{_sign(payload)}"


def _verify_signature_and_age(state: str) -> uuid.UUID:
    try:
        prefix, business_id_str, timestamp_str, _nonce, signature = state.split(":")
    except ValueError as exc:
        raise InstagramOAuthStateError("Malformed state parameter") from exc
    if prefix != "instagram":
        raise InstagramOAuthStateError("Malformed state parameter")

    payload = f"{prefix}:{business_id_str}:{timestamp_str}:{_nonce}"
    if not hmac.compare_digest(_sign(payload), signature):
        raise InstagramOAuthStateError("Invalid state signature")
    if time.time() - int(timestamp_str) > STATE_MAX_AGE_SECONDS:
        raise InstagramOAuthStateError("State parameter expired — please reconnect")
    try:
        return uuid.UUID(business_id_str)
    except ValueError as exc:
        raise InstagramOAuthStateError("Malformed business id in state parameter") from exc


def build_authorization_url(db: Session, business_id: uuid.UUID) -> str:
    """The URL to redirect the dashboard user's browser to for Meta's
    consent screen. Records the issued state in InstagramOAuthAttempt so
    verify_and_consume_state() can later enforce single-use, not just
    signature/age."""
    _require_configured()
    state = _new_signed_state(business_id)
    db.add(
        InstagramOAuthAttempt(
            business_id=business_id,
            state=state,
            expires_at=datetime.now(timezone.utc).replace(tzinfo=None)
            + timedelta(seconds=STATE_MAX_AGE_SECONDS),
        )
    )
    db.commit()

    params = {
        "client_id": settings.instagram_app_id,
        "config_id": settings.instagram_login_config_id,
        "redirect_uri": settings.instagram_oauth_redirect_uri,
        "state": state,
        "response_type": "code",
        "display": "popup",
        "prompt": "login",
    }
    return f"https://www.facebook.com/dialog/oauth?{urlencode(params)}"


def verify_and_consume_state(db: Session, state: str) -> InstagramOAuthAttempt:
    """Full validation: signature + age (forged/expired — same checks
    app/calendar/oauth.py's verify_state() does) plus single-use, the gap
    that function deliberately doesn't cover (see this module's docstring).
    Rejects missing/invalid/expired/reused state in every case. Marks the
    row consumed and returns it (not just the business_id) — the caller may
    still need it to record a pending multi-Page selection."""
    _verify_signature_and_age(state)

    attempt = db.scalars(
        select(InstagramOAuthAttempt).where(InstagramOAuthAttempt.state == state)
    ).first()
    if attempt is None:
        raise InstagramOAuthStateError("Unrecognized state parameter")
    if attempt.consumed_at is not None:
        raise InstagramOAuthStateError("This connection request was already used")
    if attempt.expires_at < datetime.now(timezone.utc).replace(tzinfo=None):
        raise InstagramOAuthStateError("State parameter expired — please reconnect")

    attempt.consumed_at = datetime.now(timezone.utc).replace(tzinfo=None)
    db.commit()
    return attempt


def _meta_error_summary(resp: httpx.Response) -> str:
    """Sprint 65 PR 7 (production hardening): structured status/error-code
    only — never the raw response body/message. Every `InstagramAuthError`
    raised from this module ends up in a `logger.warning()` call
    (app/api/instagram.py::_map_error/oauth_callback), and this PR's own
    logging requirement is explicit: Graph API response bodies must never
    reach application logs. Matches the convention
    `app/instagram/credentials.py::check_connection_health` and
    `app/channels/instagram/send.py::_failed_receipt` already use —
    `_fetch_access_token`/`discover_connectable_accounts` below were the two
    places in this codebase that hadn't caught up to it yet."""
    try:
        error = resp.json().get("error", {})
    except ValueError:
        error = {}
    return (
        f"status={resp.status_code} code={error.get('code')} subcode={error.get('error_subcode')}"
    )


def _fetch_access_token(client: httpx.Client, params: dict) -> str:
    url = f"https://graph.facebook.com/{settings.instagram_graph_version}/oauth/access_token"
    try:
        resp = client.get(url, params=params)
    except httpx.TransportError as exc:
        raise InstagramAuthError(f"Could not reach Meta's API: {type(exc).__name__}") from exc
    if resp.status_code >= 400:
        raise InstagramAuthError(f"Meta rejected the token exchange: {_meta_error_summary(resp)}")
    token = resp.json().get("access_token")
    if not token:
        raise InstagramAuthError("Meta's token exchange response did not include an access token")
    return token


def exchange_code_for_system_user_token(code: str, *, client: httpx.Client | None = None) -> str:
    """Exchange an authorization code for Unified Login's system-user token."""
    _require_configured()
    owns_client = client is None
    client = client or httpx.Client(timeout=10.0)
    try:
        return _fetch_access_token(
            client,
            {
                "client_id": settings.instagram_app_id,
                "client_secret": settings.instagram_app_secret,
                "redirect_uri": settings.instagram_oauth_redirect_uri,
                "code": code,
            },
        )
    finally:
        if owns_client:
            client.close()


@dataclass(frozen=True)
class InstagramConnectionChoice:
    page_id: str
    page_name: str
    page_access_token: str
    instagram_business_account_id: str
    instagram_username: str | None


def discover_connectable_accounts(
    system_user_access_token: str, *, client: httpx.Client | None = None
) -> list[InstagramConnectionChoice]:
    """Return Instagram accounts assigned to the authorizing business."""
    owns_client = client is None
    client = client or httpx.Client(timeout=10.0)
    try:
        url = (
            f"https://graph.facebook.com/{settings.instagram_graph_version}"
            "/me/assigned_instagram_accounts"
        )
        try:
            resp = client.get(
                url,
                params={
                    "access_token": system_user_access_token,
                    "fields": "id,username",
                },
            )
        except httpx.TransportError as exc:
            raise InstagramAuthError(f"Could not reach Meta's API: {type(exc).__name__}") from exc
        if resp.status_code >= 400:
            raise InstagramAuthError(
                f"Meta rejected the Instagram account discovery request: {_meta_error_summary(resp)}"
            )

        choices = []
        for account in resp.json().get("data", []):
            account_id = account.get("id")
            if not account_id:
                continue
            choices.append(
                InstagramConnectionChoice(
                    page_id=account_id,
                    page_name=account.get("username") or account_id,
                    page_access_token=system_user_access_token,
                    instagram_business_account_id=account_id,
                    instagram_username=account.get("username"),
                )
            )
        return choices
    finally:
        if owns_client:
            client.close()


def store_pending_choices(
    db: Session, attempt: InstagramOAuthAttempt, system_user_access_token: str
) -> str:
    """Called when a callback finds more than one eligible account.
    Encrypts and holds the system-user access token against this attempt row so
    `POST /connect/finalize` can re-run discovery for the chosen account
    without the frontend ever handling a raw Meta access token."""
    attempt.selection_token = secrets.token_urlsafe(32)
    attempt.user_access_token_encrypted = encrypt_token(system_user_access_token)
    db.commit()
    return attempt.selection_token


def get_pending_attempt(
    db: Session, business_id: uuid.UUID, selection_token: str
) -> InstagramOAuthAttempt | None:
    attempt = db.scalars(
        select(InstagramOAuthAttempt).where(
            InstagramOAuthAttempt.selection_token == selection_token,
            InstagramOAuthAttempt.business_id == business_id,
        )
    ).first()
    if attempt is None or attempt.user_access_token_encrypted is None:
        return None
    if attempt.expires_at < datetime.now(timezone.utc).replace(tzinfo=None):
        return None
    return attempt


def decrypt_pending_token(attempt: InstagramOAuthAttempt) -> str:
    return decrypt_token(attempt.user_access_token_encrypted)


def consume_pending_attempt(db: Session, attempt: InstagramOAuthAttempt) -> None:
    """One-shot: a finalized selection can't be replayed to finalize again
    (or reused to keep re-listing choices) once it has completed a
    connection."""
    attempt.user_access_token_encrypted = None
    attempt.selection_token = None
    db.commit()
