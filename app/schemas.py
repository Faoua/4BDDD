from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date

class EmpruntBase(BaseModel):
    utilisateur_id: int
    livre_id: int

class EmpruntCreate(EmpruntBase):
    date_emprunt: date

class Emprunt(EmpruntBase):
    id: int
    date_emprunt: date
    date_retour: Optional[date]

    class Config:
        orm_mode = True

class LivreBase(BaseModel):
    titre: str
    auteur: str
    date_publication: Optional[date] = None
    genre: Optional[str] = None

class LivreCreate(LivreBase):
    pass

class Livre(LivreBase):
    id: int
    disponible: bool

    class Config:
        orm_mode = True

class UtilisateurBase(BaseModel):
    nom: str
    email: EmailStr
    telephone: Optional[str] = None

class UtilisateurCreate(UtilisateurBase):
    password: Optional[str] = None

class Utilisateur(UtilisateurBase):
    id: int
    emprunts: List[Emprunt] = []

    class Config:
        orm_mode = True

class LoginRequest(BaseModel):
    email: EmailStr
    password: str