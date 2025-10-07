from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Date
from sqlalchemy.orm import relationship
from app.database import Base

class Utilisateur(Base):
    __tablename__ = "utilisateurs"
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    telephone = Column(String, nullable=True)
    hashed_password = Column(String, nullable=True)
    emprunts = relationship("Emprunt", back_populates="utilisateur", cascade="all, delete-orphan")

class Livre(Base):
    __tablename__ = "livres"
    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String, nullable=False, index=True)
    auteur = Column(String, nullable=False, index=True)
    date_publication = Column(Date, nullable=True)
    genre = Column(String, nullable=True)
    disponible = Column(Boolean, default=True)
    emprunts = relationship("Emprunt", back_populates="livre", cascade="all, delete-orphan")

class Emprunt(Base):
    __tablename__ = "emprunts"
    id = Column(Integer, primary_key=True, index=True)
    utilisateur_id = Column(Integer, ForeignKey("utilisateurs.id"))
    livre_id = Column(Integer, ForeignKey("livres.id"))
    date_emprunt = Column(Date, nullable=False)
    date_retour = Column(Date, nullable=True)

    utilisateur = relationship("Utilisateur", back_populates="emprunts")
    livre = relationship("Livre", back_populates="emprunts")
