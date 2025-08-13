"""add content column to posts table

Revision ID: c53c7b064746
Revises: bf5cb48b5a1f
Create Date: 2025-08-13 14:29:31.253371

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c53c7b064746'
down_revision: Union[str, Sequence[str], None] = 'bf5cb48b5a1f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('content',sa.String,nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts','content')
    pass
