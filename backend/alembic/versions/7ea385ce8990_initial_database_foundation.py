"""initial database foundation

Revision ID: 7ea385ce8990
Revises:
Create Date: 2026-08-21 10:53:28.570897

"""
from collections.abc import Sequence

# revision identifiers, used by Alembic.
revision: str = '7ea385ce8990'
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
