"""Merge Instagram and Tech Provider migration heads.

Revision ID: e3c4a1b6d7f8
Revises: d3f7a10b92c4, 633a0b1814ca
Create Date: 2026-11-27
"""

from typing import Sequence, Union

revision: str = "e3c4a1b6d7f8"
down_revision: Union[str, Sequence[str], None] = ("d3f7a10b92c4", "633a0b1814ca")
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
