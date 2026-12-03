"""pay approvals: a decision, pay it or don't pay it

Revision ID: 0022
Revises: 0021
Create Date: 2026-12-03
"""
import sqlalchemy as sa
from alembic import op

revision = "0022"
down_revision = "0021"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("pay_approvals", sa.Column("decision", sa.String(10), nullable=False, server_default="approved"))
    op.create_check_constraint("ck_pay_approval_decision", "pay_approvals", "decision IN ('approved', 'declined')")


def downgrade() -> None:
    op.drop_constraint("ck_pay_approval_decision", "pay_approvals", type_="check")
    op.drop_column("pay_approvals", "decision")
