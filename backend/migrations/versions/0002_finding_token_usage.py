"""Add model token usage metadata to agent findings."""

import sqlalchemy as sa
from alembic import op
from sqlalchemy import inspect

revision = "0002_token_usage"
down_revision = "0001_initial"
branch_labels = None
depends_on = None


def upgrade() -> None:
    columns = {column["name"] for column in inspect(op.get_bind()).get_columns("findings")}
    if "token_usage" not in columns:
        op.add_column(
            "findings",
            sa.Column("token_usage", sa.JSON(), nullable=False, server_default=sa.text("'{}'")),
        )


def downgrade() -> None:
    columns = {column["name"] for column in inspect(op.get_bind()).get_columns("findings")}
    if "token_usage" in columns:
        op.drop_column("findings", "token_usage")
