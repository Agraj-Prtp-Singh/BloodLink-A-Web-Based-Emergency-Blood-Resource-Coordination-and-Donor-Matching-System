"""add last donation date to donor profiles

Revision ID: 12a73c537cf2
Revises: 
Create Date: 2026-12-19 16:31:53.692261

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '12a73c537cf2'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'donor_profiles',
        sa.Column('last_donation_date', sa.Date(), nullable=True)
    )

def downgrade() -> None:
    op.drop_column('donor_profiles', 'last_donation_date')
