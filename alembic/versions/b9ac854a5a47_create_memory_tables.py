"""create_memory_tables

Revision ID: b9ac854a5a47
Revises: 
Create Date: 2026-06-09 17:10:28.928092

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


import pgvector.sqlalchemy

# revision identifiers, used by Alembic.
revision: str = 'b9ac854a5a47'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute('CREATE EXTENSION IF NOT EXISTS vector;')
    
    op.create_table(
        'episodic_memory',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('issue_title', sa.String(), nullable=False),
        sa.Column('issue_body', sa.Text(), nullable=False),
        sa.Column('resolution_steps', sa.Text(), nullable=False),
        sa.Column('embedding', pgvector.sqlalchemy.Vector(768), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    
    op.create_table(
        'semantic_memory',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('file_path', sa.String(), nullable=True),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('embedding', pgvector.sqlalchemy.Vector(768), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    
    op.create_table(
        'failure_memory',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('issue_id', sa.String(), nullable=False),
        sa.Column('attempt_number', sa.Integer(), nullable=False),
        sa.Column('failed_patch', sa.Text(), nullable=False),
        sa.Column('error_output', sa.Text(), nullable=False),
        sa.Column('reflection', sa.Text(), nullable=False),
        sa.Column('embedding', pgvector.sqlalchemy.Vector(768), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('failure_memory')
    op.drop_table('semantic_memory')
    op.drop_table('episodic_memory')
    op.execute('DROP EXTENSION IF EXISTS vector;')
