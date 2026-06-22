"""add theme and milestones

Revision ID: 0002
Revises: 0001
Create Date: 2026-01-01 00:01:00
"""
from alembic import op
import sqlalchemy as sa

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.add_column("users", sa.Column("theme", sa.String(), server_default="Metallic Studio", nullable=False))
    op.add_column("users", sa.Column("milestones_seen", sa.String(), server_default="", nullable=False))

def downgrade() -> None:
    op.drop_column("users", "milestones_seen")
    op.drop_column("users", "theme")
