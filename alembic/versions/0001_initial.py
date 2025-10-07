"""initial

Revision ID: 0001
Revises: 
Create Date: 2025-10-06 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0001'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'utilisateurs',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('nom', sa.String(), nullable=False),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('telephone', sa.String(), nullable=True),
        sa.Column('hashed_password', sa.String(), nullable=True),
    )
    op.create_table(
        'livres',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('titre', sa.String(), nullable=False),
        sa.Column('auteur', sa.String(), nullable=False),
        sa.Column('date_publication', sa.Date(), nullable=True),
        sa.Column('genre', sa.String(), nullable=True),
        sa.Column('disponible', sa.Boolean(), nullable=True),
    )
    op.create_table(
        'emprunts',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('utilisateur_id', sa.Integer(), sa.ForeignKey('utilisateurs.id')),
        sa.Column('livre_id', sa.Integer(), sa.ForeignKey('livres.id')),
        sa.Column('date_emprunt', sa.Date(), nullable=False),
        sa.Column('date_retour', sa.Date(), nullable=True),
    )

def downgrade():
    op.drop_table('emprunts')
    op.drop_table('livres')
    op.drop_table('utilisateurs')
