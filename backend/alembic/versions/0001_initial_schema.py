"""initial schema

Revision ID: 0001
Revises:
Create Date: 2026-01-01 00:00:00
"""
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id",             sa.Integer(),  primary_key=True, index=True),
        sa.Column("name",           sa.String(),   nullable=True),
        sa.Column("email",          sa.String(),   nullable=False, unique=True, index=True),
        sa.Column("hashed_pw",      sa.String(),   nullable=False),
        sa.Column("level",          sa.String(),   server_default="Beginner"),
        sa.Column("goal",           sa.String(),   server_default="General Fitness"),
        sa.Column("equipment",      sa.String(),   server_default="None"),
        sa.Column("duration",       sa.Integer(),  server_default="30"),
        sa.Column("injuries",       sa.String(),   server_default="None"),
        sa.Column("soreness",       sa.String(),   server_default="None"),
        sa.Column("yoga_day",       sa.Boolean(),  server_default="false"),
        sa.Column("streak",         sa.Integer(),  server_default="0"),
        sa.Column("last_workout",   sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at",     sa.DateTime(timezone=True), server_default=sa.text("now()")),
    )
    op.create_table(
        "workouts",
        sa.Column("id",           sa.Integer(),  primary_key=True, index=True),
        sa.Column("user_id",      sa.Integer(),  sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("title",        sa.String(),   nullable=True),
        sa.Column("goal",         sa.String(),   nullable=True),
        sa.Column("level",        sa.String(),   nullable=True),
        sa.Column("equipment",    sa.String(),   nullable=True),
        sa.Column("duration",     sa.Integer(),  nullable=True),
        sa.Column("injuries",     sa.String(),   nullable=True),
        sa.Column("soreness",     sa.String(),   nullable=True),
        sa.Column("from_cache",   sa.Boolean(),  server_default="false"),
        sa.Column("payload",      sa.Text(),     nullable=True),
        sa.Column("completed",    sa.Boolean(),  server_default="false"),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at",   sa.DateTime(timezone=True), server_default=sa.text("now()")),
    )
    op.create_index("ix_workouts_user_completed", "workouts", ["user_id", "completed"])
    op.create_index("ix_workouts_completed_at",   "workouts", ["completed_at"])

def downgrade() -> None:
    op.drop_index("ix_workouts_completed_at",   table_name="workouts")
    op.drop_index("ix_workouts_user_completed", table_name="workouts")
    op.drop_table("workouts")
    op.drop_table("users")
