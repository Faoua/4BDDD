from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db
from app.schemas import LoginRequest
from app.crud import verify_user_credentials
from typing import List

router = APIRouter()

# ---------- Création d'utilisateur ----------
@router.post("/", response_model=schemas.Utilisateur)
def create_user(user: schemas.UtilisateurCreate, db: Session = Depends(get_db)):
    existing = crud.get_user_by_email(db, user.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email déjà utilisé")
    return crud.create_user(db, user)

# ---------- Lecture d'utilisateur ----------
@router.get("/{user_id}", response_model=schemas.Utilisateur)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    return db_user

# ---------- Connexion utilisateur ----------
@router.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = verify_user_credentials(db, request.email, request.password)
    return {"message": f"Connexion réussie. Bienvenue {user.nom} !"}

#  Récupérer les emprunts d'un utilisateur
@router.get("/{user_id}/emprunts", response_model=List[schemas.Emprunt])
def get_user_emprunts(user_id: int, db: Session = Depends(get_db)):
    emprunts = crud.get_user_loans(db, user_id)
    if not emprunts:
        raise HTTPException(status_code=404, detail="Aucun emprunt trouvé pour cet utilisateur")
    return emprunts
