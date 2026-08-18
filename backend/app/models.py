"""ORM models — the database schema as Python classes.

Each class maps to one table (see documentation/DATABASE.md). Every
business-owned table carries `business_id` for multi-tenant scoping, which is
the foundation of keeping one customer's data isolated from another's.

Notes for learners:
- UUIDs are generated in Python (`default=uuid4`) so rows have an id before
  they hit the database.
- `created_at` / `updated_at` use the database clock (`server_default=now()`).
- Status fields are plain strings for MVP flexibility; allowed values are noted
  in comments. We can tighten these into CHECK constraints / enums later.
- `kb_entries.embedding` uses pgvector. The dimension (1536) is provisional and
  will be set to match the chosen embedding model via a future migration.
"""

from __future__ import annotations

import uuid
from datetime import datetime

from pgvector.sqlalchemy import Vector
from sqlalchemy import ForeignKey, Index, Numeric, String, Text, UniqueConstraint, func, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.jobs.models import JobOutbox, JobStatus  # noqa: F401  — register on Base.metadata
from app.meta import TOKEN_SOURCE_MANUAL


class Business(Base):
    __tablename__ = "businesses"
    __table_args__ = (
        # Partial (not full) unique: whatsapp_phone_number_id is NULL for every
        # business that hasn't connected WhatsApp yet, and those NULLs must
        # coexist. Only actually-connected numbers need to be distinct — two
        # businesses sharing one Meta phone_number_id would have the webhook
        # route that number's inbound messages to whichever business connected
        # it last (app/webhooks/whatsapp.py looks businesses up by this field).
        Index(
            "uq_businesses_whatsapp_phone_number_id",
            "whatsapp_phone_number_id",
            unique=True,
            postgresql_where=text("whatsapp_phone_number_id IS NOT NULL"),
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(255))
    vertical: Mapped[str | None] = mapped_column(String(100), nullable=True)  # "industry" at signup
    timezone: Mapped[str] = mapped_column(String(64), default="UTC")
    contact_email: Mapped[str | None] = mapped_column(String(320), nullable=True)
    country: Mapped[str | None] = mapped_column(String(100), nullable=True)
    whatsapp_phone_number_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    whatsapp_business_account_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    # The Meta Business Portfolio ("Business Manager") that owns the WABA
    # above (Sprint 82). Manual onboarding never captures it — the business
    # pastes a WABA id and a phone number id, and Meta doesn't hand the
    # portfolio id over in either of those calls — so it stays NULL for every
    # guided-manual customer. Embedded Signup gets it from the popup's own
    # callback, where it's the id needed to tell two WABAs owned by different
    # portfolios apart, and to read a business's verification status.
    meta_business_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    # Meta Conversions API for Business Messaging (Sprint 73): the dataset a
    # LeadSubmitted event is posted to. Not a secret and not something a
    # business enters — resolved lazily from `GET /{WABA_ID}/dataset` the
    # first time a conversion event is actually sent, then cached here (see
    # app/whatsapp/conversions.py::resolve_dataset_id). NULL means "not
    # looked up yet," never "no dataset" — nothing fabricates a value.
    whatsapp_dataset_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    # The actual dialable number (e.g. "+1 555 123 4567"), distinct from
    # whatsapp_phone_number_id (a Meta-internal identifier, not a phone
    # number). Meta returns this from the same verify_whatsapp_credentials()
    # call already made at connect time — captured here (Sprint 72) so the
    # wizard's verify step can tell a business owner which number to
    # actually text, instead of only referencing "your connected number."
    whatsapp_display_phone_number: Mapped[str | None] = mapped_column(String(32), nullable=True)
    mode: Mapped[str] = mapped_column(String(16), default="assisted")  # assisted | autonomous
    # created | live — see ONBOARDING_ARCHITECTURE.md §2.1. Only "created" is set
    # by anything today; "live" is reserved for the future go-live milestone.
    onboarding_status: Mapped[str] = mapped_column(String(32), default="created")
    # not_connected | pending_verification | connected — set by
    # app/api/whatsapp.py's connect/disconnect routes. "pending_verification"
    # is not written by any path today; it's the state Embedded Signup will
    # sit in between the popup closing and registration completing.
    whatsapp_connection_status: Mapped[str] = mapped_column(String(24), default="not_connected")
    # not_registered | registered — whether POST /{PHONE_NUMBER_ID}/register
    # has succeeded for this number (Sprint 82). A number can be connected
    # (credentials verify, Meta knows the number) and still not registered,
    # in which case it can neither send nor receive — which is exactly why
    # this is tracked separately from whatsapp_connection_status rather than
    # folded into it. Manual onboarding customers register their own number
    # inside Meta's console, so nothing in the manual flow writes this;
    # Embedded Signup makes the /register call itself and will.
    whatsapp_registration_status: Mapped[str] = mapped_column(
        String(24), default="not_registered", server_default="not_registered"
    )
    website_url: Mapped[str | None] = mapped_column(String(512), nullable=True)
    trial_ends_at: Mapped[datetime | None] = mapped_column(nullable=True)
    # {"mon": {"open": "09:00", "close": "17:00"}, ..., "sun": null} — a day's
    # value is null for "closed". NULL (the column, not a day) means "not
    # configured yet" — availability filtering skips the working-hours step
    # rather than blocking all bookings. See DEC-032.
    working_hours: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    clerk_user_id: Mapped[str] = mapped_column(String(255), unique=True)
    email: Mapped[str] = mapped_column(String(320))
    role: Mapped[str] = mapped_column(String(16), default="owner")  # owner | staff
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class Customer(Base):
    __tablename__ = "customers"
    __table_args__ = (
        # NULL wa_phone is allowed (Postgres treats NULLs as distinct under a
        # UNIQUE constraint) — a manually-added customer (Sprint 37) may not
        # have a WhatsApp number yet; the constraint still fully protects
        # every customer that does have one.
        UniqueConstraint("business_id", "wa_phone", name="uq_customer_business_phone"),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    wa_phone: Mapped[str | None] = mapped_column(String(32), nullable=True)
    display_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    # Manual-entry fields (Sprint 37) — never populated by the WhatsApp
    # webhook, only by POST/PATCH /api/v1/customers.
    email: Mapped[str | None] = mapped_column(String(320), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    # Sprint 38 — set by manual lead creation (POST /api/v1/leads) or
    # POST/PATCH /api/v1/customers; never by the WhatsApp webhook.
    company: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class Conversation(Base):
    __tablename__ = "conversations"
    __table_args__ = (
        Index("ix_conversations_business_status_last", "business_id", "status", "last_message_at"),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.id", ondelete="CASCADE"))
    status: Mapped[str] = mapped_column(String(16), default="active")  # active | escalated | closed
    # Click-to-WhatsApp click id (Sprint 73). Present only when this thread
    # started from a CTWA ad — Meta puts it in the `referral` object on the
    # *first* inbound message of such a conversation and never repeats it,
    # so it is captured once (MessagingService.record_inbound) and never
    # overwritten. NULL means this conversation is not attributable to an
    # ad, which is the normal case; it is the hard precondition for sending
    # a Conversions API event (app/whatsapp/conversions.py) and is never
    # defaulted, guessed, or backfilled.
    ctwa_clid: Mapped[str | None] = mapped_column(String(512), nullable=True)
    # Sprint 65 PR 4: which ChannelProvider this conversation's messages
    # arrived through (e.g. "whatsapp", "instagram") — matches
    # NormalizedMessage.channel (app/channels/base/message.py). A
    # Conversation is 1:1 with a Customer, and a Customer is looked up by
    # (business_id, wa_phone) alone — WhatsApp phone numbers and Instagram
    # IGSIDs are separate, never-colliding identifier spaces (no
    # cross-channel customer merging exists), so a conversation is
    # single-channel for its whole lifetime by construction. Set once at
    # creation (MessagingService._get_or_create_conversation), never
    # changed after. Defaults to "whatsapp" so every pre-existing row
    # (created before this column existed, back when WhatsApp was the only
    # channel) backfills correctly — see the migration.
    channel: Mapped[str] = mapped_column(String(32), default="whatsapp", server_default="whatsapp")
    window_expires_at: Mapped[datetime | None] = mapped_column(nullable=True)
    last_message_at: Mapped[datetime | None] = mapped_column(nullable=True)
    # Rolling summary of this conversation's messages older than the raw
    # history window fed to the LLM (app/ai/memory.py). NULL = no summary
    # generated yet (conversation hasn't exceeded the window). See DEC-034.
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    # Watermark: how many of this conversation's oldest messages `summary`
    # already covers. Compared against (total messages - HISTORY_LIMIT) to
    # decide whether the summary needs regenerating. See DEC-034.
    summary_message_count: Mapped[int | None] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class Message(Base):
    __tablename__ = "messages"
    __table_args__ = (
        Index("ix_messages_conversation_created", "conversation_id", "created_at"),
        # Critical audit fix #2, Part D: backs
        # app/services/replies.py::recover_stale_sending_messages' sweep for
        # Messages stuck in "sending" past a timeout — partial, same
        # reasoning as app/jobs/models.py's ix_job_outbox_zombie, since
        # "sending" is always a tiny, transient slice of a table that
        # otherwise grows unboundedly with every inbound/outbound message.
        Index(
            "ix_messages_sending_updated",
            "status",
            "updated_at",
            postgresql_where=text("status = 'sending'"),
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    conversation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("conversations.id", ondelete="CASCADE")
    )
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    direction: Mapped[str] = mapped_column(String(16))  # inbound | outbound
    wa_message_id: Mapped[str | None] = mapped_column(String(128), unique=True, nullable=True)
    body: Mapped[str] = mapped_column(Text)
    type: Mapped[str] = mapped_column(String(32), default="text")
    status: Mapped[str] = mapped_column(
        String(24), default="received"
    )  # received | pending_approval | sending | sent | failed | rejected | escalated
    ai_meta: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    # Sprint 65 PR 6: list of {kind, url, mime_type, caption} dicts, the same
    # shape as app.channels.base.message.MediaRef serialized for storage —
    # empty/null for a text-only message. Populated from NormalizedMessage.media
    # on inbound (MessagingService.record_inbound) and read back into
    # OutboundMessage.media on outbound (MessagingService._send).
    media: Mapped[list[dict] | None] = mapped_column(JSONB, nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    # Critical audit fix #2, Part D: the only way to tell how long a Message
    # has been sitting in its *current* status (specifically "sending" —
    # see recover_stale_sending_messages above) — created_at reflects when
    # the row was first written (e.g. when an Assisted-Mode draft entered
    # the pending-approval queue), which can be arbitrarily long before a
    # human later approves it and it briefly moves through "sending".
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class KbEntry(Base):
    __tablename__ = "kb_entries"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    title: Mapped[str] = mapped_column(String(512))
    content: Mapped[str] = mapped_column(Text)
    # 384 = BAAI/bge-small-en-v1.5 (local embeddings). Changing provider to a
    # different dimension requires a migration. See app/ai/embeddings.
    embedding: Mapped[list[float] | None] = mapped_column(Vector(384), nullable=True)
    # Draft -> Review -> Approve -> Publish (Sprint 69, DEC-039). Manually
    # typed facts are published immediately (the owner already reviewed their
    # own text by definition); only website import creates "draft" rows.
    # Retrieval (app/ai/knowledge_base.py) filters to "published" only — a
    # draft must never ground a live customer-facing answer.
    status: Mapped[str] = mapped_column(String(20), default="published", server_default="published")
    # Shared by every chunk from one website import, so a whole scrape can be
    # reviewed/approved together. NULL for manually-typed entries.
    import_batch_id: Mapped[uuid.UUID | None] = mapped_column(nullable=True, index=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class Appointment(Base):
    __tablename__ = "appointments"
    __table_args__ = (Index("ix_appointments_business_starts", "business_id", "starts_at"),)

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.id", ondelete="CASCADE"))
    conversation_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("conversations.id", ondelete="SET NULL"), nullable=True
    )
    google_event_id: Mapped[str | None] = mapped_column(String(255), nullable=True)
    starts_at: Mapped[datetime] = mapped_column()
    ends_at: Mapped[datetime] = mapped_column()
    status: Mapped[str] = mapped_column(
        String(16), default="booked"
    )  # booked | rescheduled | cancelled
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class Escalation(Base):
    __tablename__ = "escalations"
    __table_args__ = (Index("ix_escalations_business_status", "business_id", "status"),)

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    conversation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("conversations.id", ondelete="CASCADE")
    )
    reason: Mapped[str] = mapped_column(
        String(32)
    )  # low_confidence | customer_request | external_failure | automation_failed | other
    status: Mapped[str] = mapped_column(String(16), default="open")  # open | resolved
    # Self-claim, not assign-to-others (Sprint 69) — there's no team roster/
    # picker UI, so a team member claims a queue item for themself rather
    # than assigning a colleague's escalation for them.
    assigned_to: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    resolved_by: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    resolved_at: Mapped[datetime | None] = mapped_column(nullable=True)


class Lead(Base):
    __tablename__ = "leads"
    __table_args__ = (
        UniqueConstraint("business_id", "customer_id", name="uq_lead_business_customer"),
        Index("ix_leads_business_stage", "business_id", "stage"),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.id", ondelete="CASCADE"))
    # new | contacted | qualified | proposal_sent | negotiation | won | lost
    # Plain string (no CHECK constraint), matching Message.status/Conversation.status;
    # validated at the API boundary instead (see app/api/leads.py's LeadStage Literal).
    stage: Mapped[str] = mapped_column(String(32), default="new")
    source: Mapped[str | None] = mapped_column(String(64), nullable=True)
    estimated_value: Mapped[float | None] = mapped_column(Numeric(12, 2), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    next_follow_up_at: Mapped[datetime | None] = mapped_column(nullable=True)
    assigned_to: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class LeadEvent(Base):
    """Append-only history for a Lead — timeline/audit trail only, never mutated.

    Deliberately has no business_id: every query reaches this table by joining
    through Lead.business_id (see app/services/leads.py), since it's always
    accessed in the context of a specific, already-tenant-scoped lead.
    """

    __tablename__ = "lead_events"
    __table_args__ = (Index("ix_lead_events_lead_created", "lead_id", "created_at"),)

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    lead_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("leads.id", ondelete="CASCADE"), index=True
    )
    # lead_created | stage_change | notes_updated | follow_up_set | assigned
    type: Mapped[str] = mapped_column(String(32))
    from_value: Mapped[str | None] = mapped_column(Text, nullable=True)
    to_value: Mapped[str | None] = mapped_column(Text, nullable=True)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class CalendarCredential(Base):
    __tablename__ = "calendar_credentials"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), unique=True
    )
    refresh_token_encrypted: Mapped[str] = mapped_column(Text)
    calendar_id: Mapped[str | None] = mapped_column(String(255), nullable=True)
    scopes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class WhatsAppCredential(Base):
    """A business's WhatsApp credentials (Sprint 69) — mirrors
    CalendarCredential's shape exactly (one row per business, secrets
    encrypted at rest with the same Fernet key). `Business.
    whatsapp_phone_number_id`/`whatsapp_business_account_id` are not
    secrets and stay where they already were; only the actual credentials
    live here.

    Sprint 82 (Tech Provider) made this row serve two onboarding paths, with
    `token_source` as the discriminator (see app/meta.py):

    * `manual` — guided-manual v1. The business owns its Meta App, so both
      `access_token_encrypted` and `app_secret_encrypted` are theirs.
    * `embedded_signup` — Stoneveil's Tech Provider app serves the business.
      The access token is still per-business (a Business Integration System
      User token Meta issues for that business), but there is no
      per-business app secret at all: Meta signs their webhooks with
      Stoneveil's `META_APP_SECRET`. Hence `app_secret_encrypted` being
      nullable — NULL is the correct, meaningful value for those rows, not a
      missing one, and `app/whatsapp/credentials.py::get_webhook_signing_
      secret` is the single place that resolves which secret applies.
    """

    __tablename__ = "whatsapp_credentials"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), unique=True
    )
    access_token_encrypted: Mapped[str] = mapped_column(Text)
    # NULL only for token_source="embedded_signup" — see the class docstring.
    app_secret_encrypted: Mapped[str | None] = mapped_column(Text, nullable=True)
    # manual | embedded_signup (app/meta.py::TOKEN_SOURCE_*). server_default
    # so every row that existed before Sprint 82 — all of them guided-manual
    # by definition, since Embedded Signup has never run — reads back as
    # "manual" without a data migration.
    token_source: Mapped[str] = mapped_column(
        String(24), default=TOKEN_SOURCE_MANUAL, server_default=TOKEN_SOURCE_MANUAL
    )
    # What Meta calls this token, verbatim from GET /debug_token's `type`
    # (e.g. "SYSTEM_USER"). NULL for rows predating Sprint 82 and for manual
    # connections, which never call debug_token — recorded rather than
    # assumed, so a token whose type isn't what onboarding expected is
    # visible instead of inferred.
    token_type: Mapped[str | None] = mapped_column(String(32), nullable=True)
    # Space-separated scopes Meta reported for this token, again from
    # debug_token. Stored as text, not parsed into a table: nothing queries
    # by scope, and the one real use is answering "why did this call 403."
    granted_scopes: Mapped[str | None] = mapped_column(Text, nullable=True)
    # NULL means "never expires" (System User tokens report expires_at=0) or
    # "not known" — deliberately not distinguished, because both lead to the
    # same reactive handling: watch for Meta rejecting the token, don't
    # pre-emptively trust a clock.
    token_expires_at: Mapped[datetime | None] = mapped_column(nullable=True)
    # The 6-digit two-step-verification PIN, encrypted with the same Fernet
    # key as the token above. Embedded Signup generates this itself and
    # passes it to /register (the business owner never invents or sees one);
    # it must be retained because re-registering the same number later
    # requires the identical PIN. NULL for every manual connection, where the
    # owner set their own PIN inside Meta's console and Stoneveil never
    # learns it.
    two_factor_pin_encrypted: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class WhatsAppOnboardingAttempt(Base):
    """One Embedded Signup attempt — the row that makes an onboarding flow
    resumable, auditable, and safe against replay (Sprint 82, Task 4).

    Mirrors the shape the Instagram OAuth flow arrived at, for the same
    reasons: a signed `state` alone (what app/calendar/oauth.py does) proves
    the callback wasn't forged and isn't stale, but not that it hasn't
    already been used. An Embedded Signup callback spends its authorization
    code on a token exchange, a /register call and a webhook subscription —
    replaying one is not a harmless duplicate, so single-use has to be
    enforced by something durable. That's this table: `state` is UNIQUE, and
    `consumed_at` is what makes the second attempt to use it fail.

    It also answers "what happened to that connection the owner started
    yesterday and never finished" — `status` plus `failure_reason` turn a
    silent abandonment into a support-answerable question, which the current
    manual flow simply cannot do (it writes nothing until success).

    Written by the Embedded Signup provider, which lands in a later sprint;
    the state lifecycle itself lives in
    `app/whatsapp/onboarding_attempts.py` and is exercised by its tests.
    """

    __tablename__ = "whatsapp_onboarding_attempts"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    # The signed CSRF state handed to Meta's popup and returned in its
    # callback. UNIQUE is what enforces single-use at the database level
    # rather than only in application code.
    state: Mapped[str] = mapped_column(String(255), unique=True)
    # pending | completed | failed — the literals live in
    # app/whatsapp/onboarding_attempts.py, which owns every transition
    # between them (this module can't import it without a cycle).
    status: Mapped[str] = mapped_column(String(16), default="pending", server_default="pending")
    # Why a failed attempt failed, in engineer-readable terms (a Meta error
    # code, a state rejection). Never shown to a business owner verbatim —
    # the UI maps failures to its own copy — and never carries a token, a
    # secret, or a Graph API response body.
    failure_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    expires_at: Mapped[datetime] = mapped_column()
    consumed_at: Mapped[datetime | None] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class InstagramCredential(Base):
    """A business's connected Instagram professional account (Sprint 65 PR
    2) — mirrors WhatsAppCredential's shape: one row per business, secrets
    encrypted at rest with the same Fernet key. `instagram_business_account_id`
    is additionally unique so one IG account can't be claimed by two
    businesses (app/instagram/credentials.py turns a violation into a clear
    409, not a raw IntegrityError)."""

    __tablename__ = "instagram_credentials"
    __table_args__ = (
        UniqueConstraint(
            "instagram_business_account_id", name="uq_instagram_credentials_ig_account_id"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), unique=True
    )
    page_id: Mapped[str] = mapped_column(String(64))
    page_access_token_encrypted: Mapped[str] = mapped_column(Text)
    instagram_business_account_id: Mapped[str] = mapped_column(String(64))
    instagram_username: Mapped[str | None] = mapped_column(String(255), nullable=True)
    # connected | needs_reconnect | invalid_credentials | permission_revoked
    # — see app/instagram/credentials.py::check_connection_health for how
    # this is (re)computed; there is no "disconnected" value here, that
    # state is the row's absence, same convention as stored/None elsewhere.
    connection_status: Mapped[str] = mapped_column(String(24), default="connected")
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class InstagramOAuthAttempt(Base):
    """Short-lived, server-side bridge for Instagram's OAuth connect flow
    (Sprint 65 PR 2). Two jobs, one row, reused across the flow's two phases
    rather than two tables:

    1. Before the callback: `state` is the signed, single-use nonce
       app/instagram/oauth.py issues — adds single-use enforcement
       app/calendar/oauth.py's own state scheme doesn't have (it only checks
       signature + age).
    2. After a callback that finds more than one eligible Page:
       `user_access_token_encrypted` + `selection_token` turn this same row
       into the temporary handle `POST /connect/finalize` uses to complete a
       specific choice, without ever sending a raw Meta access token to the
       frontend and back.
    """

    __tablename__ = "instagram_oauth_attempts"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("businesses.id", ondelete="CASCADE"))
    state: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    consumed_at: Mapped[datetime | None] = mapped_column(nullable=True)
    selection_token: Mapped[str | None] = mapped_column(
        String(64), unique=True, nullable=True, index=True
    )
    user_access_token_encrypted: Mapped[str | None] = mapped_column(Text, nullable=True)
    expires_at: Mapped[datetime] = mapped_column()
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class ExecutionTrace(Base):
    """One row per customer turn's app/ai/plan.py::ExecutionPlan (Sprint 76)
    — a dedicated table, not another ai_meta key, because a trace is
    turn-level (one turn can produce up to two Message rows, per Sprint 74's
    MAX_TOOL_CALLS_PER_TURN) and Objectives B/C/D all want to query/compare/
    aggregate whole plans, including domains the plan *skipped*, which no
    single Message row owns.

    Write-once, never retroactively updated: `result_message_ids` records
    which Message row(s) this turn produced, and "execution outcome" for
    Assisted-Mode actions (approved/rejected/executed later, asynchronously,
    by app/services/replies.py) is derived at *read* time by joining to
    those Messages' current status — see app/services/execution_traces.py.
    This keeps replies.py completely untouched by this sprint.
    """

    __tablename__ = "execution_traces"
    __table_args__ = (
        Index("ix_execution_traces_business_created", "business_id", "created_at"),
        # Critical audit fix #3, Part C: backs
        # app/ai/processing.py::generate_reply_into_session's idempotency
        # check ("has this trigger already been processed?") — without it,
        # that check would be a full scan of a table that grows with every
        # customer turn forever. Partial + unique, not just an index: NULL
        # coexists many times over (same reasoning as Business.
        # whatsapp_phone_number_id / Message.wa_message_id elsewhere in this
        # file), but a *real* trigger_message_id can back at most one
        # committed trace — this is the actual, DB-enforced backstop against
        # ever durably recording two replies for the same inbound message,
        # not just an optimization.
        Index(
            "uq_execution_traces_trigger_message_id",
            "trigger_message_id",
            unique=True,
            postgresql_where=text("trigger_message_id IS NOT NULL"),
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    business_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"), index=True
    )
    conversation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("conversations.id", ondelete="CASCADE"), index=True
    )
    # The inbound Message that triggered this turn. Nullable + SET NULL:
    # a trace should outlive the message it came from being touched by
    # anything else this schema might do to Message rows later.
    trigger_message_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("messages.id", ondelete="SET NULL"), nullable=True
    )
    # app/ai/intent.py::ConversationCategory value — conversation | capability
    # | knowledge | action.
    category: Mapped[str] = mapped_column(String(16))
    # {"category", "steps": [{"domain", "action", "role", "tools": [...]}],
    # "clarification_hint": str | null} — the ExecutionPlan actually built,
    # including why planning stopped early if it did (see
    # app/services/execution_traces.py::_serialize_plan and
    # app/ai/plan.py::ExecutionPlan).
    plan: Mapped[dict] = mapped_column(JSONB)
    # [{"tool_name", "agent_role"}, ...] — what the model actually proposed
    # from the plan's offered tools, capped at MAX_TOOL_CALLS_PER_TURN. Can
    # be fewer than `plan.steps` (the model isn't required to use every
    # tool it's offered), informing "abandoned" plans (Objective E).
    proposed_tool_calls: Mapped[list] = mapped_column(JSONB)
    # The outbound Message row(s) this turn produced, in order — joined at
    # read time for current status/tool_result, never duplicated here.
    result_message_ids: Mapped[list] = mapped_column(JSONB)
    duration_ms: Mapped[int] = mapped_column()
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
