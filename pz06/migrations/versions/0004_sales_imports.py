"""Учитывать уже импортированные месяцы."""
from alembic import op
import sqlalchemy as sa

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sales_imports",
        sa.Column("month", sa.String(7), primary_key=True),
        sa.Column("checksum", sa.String(64), nullable=False),
        sa.Column("row_count", sa.Integer, nullable=False),
    )


def downgrade():
    op.drop_table("sales_imports")
