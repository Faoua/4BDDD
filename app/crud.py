from sqlalchemy import select
from sqlalchemy.orm import Session
from app import models, schemas
from passlib.context import CryptContext
from fastapi import HTTPException
from datetime import date

# ----- Configuration du hashage -----
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ---------- UTILISATEURS ----------
def get_user(db: Session, user_id: int):
    return db.execute(select(models.Utilisateur).where(models.Utilisateur.id == user_id)).scalars().first()

def get_user_by_email(db: Session, email: str):
    return db.execute(select(models.Utilisateur).where(models.Utilisateur.email == email)).scalars().first()

def create_user(db: Session, user: schemas.UtilisateurCreate):
    hashed = pwd_context.hash(user.password) if user.password else None
    db_user = models.Utilisateur(
        nom=user.nom,
        email=user.email,
        telephone=user.telephone,
        hashed_password=hashed
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def verify_user_credentials(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=400, detail="Utilisateur introuvable")
    if not pwd_context.verify(password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Mot de passe incorrect")
    return user


# ---------- LIVRES ----------
def create_book(db: Session, book: schemas.LivreCreate):
    db_book = models.Livre(
        titre=book.titre,
        auteur=book.auteur,
        date_publication=book.date_publication,
        genre=book.genre
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def list_books(db: Session, skip: int = 0, limit: int = 100):
    return db.execute(select(models.Livre).offset(skip).limit(limit)).scalars().all()

def search_books(db: Session, titre: str = None, auteur: str = None, genre: str = None):
    q = select(models.Livre)
    if titre:
        q = q.where(models.Livre.titre.ilike(f"%{titre}%"))
    if auteur:
        q = q.where(models.Livre.auteur.ilike(f"%{auteur}%"))
    if genre:
        q = q.where(models.Livre.genre.ilike(f"%{genre}%"))
    return db.execute(q).scalars().all()

def get_book(db: Session, book_id: int):
    return db.execute(select(models.Livre).where(models.Livre.id == book_id)).scalars().first()

def set_book_availability(db: Session, book: models.Livre, disponible: bool):
    book.disponible = disponible
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

from fastapi import HTTPException

# 🔹 Modifier un livre existant
def update_book(db: Session, book_id: int, book_update: schemas.LivreCreate):
    book = get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Livre introuvable")

    # Mise à jour des champs
    book.titre = book_update.titre
    book.auteur = book_update.auteur
    book.date_publication = book_update.date_publication
    book.genre = book_update.genre

    db.add(book)
    db.commit()
    db.refresh(book)
    return book


# 🔹 Supprimer un livre
def delete_book(db: Session, book_id: int):
    book = get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Livre introuvable")

    db.delete(book)
    db.commit()
    return {"message": f"Livre '{book.titre}' supprimé avec succès"}

# ---------- EMPRUNTS ----------
def borrow_book(db: Session, emprunt: schemas.EmpruntCreate):
    user = get_user(db, emprunt.utilisateur_id)
    if not user:
        raise ValueError("Utilisateur introuvable")
    book = get_book(db, emprunt.livre_id)
    if not book:
        raise ValueError("Livre introuvable")
    if not book.disponible:
        raise ValueError("Livre non disponible")

    db_emprunt = models.Emprunt(
        utilisateur_id=emprunt.utilisateur_id,
        livre_id=emprunt.livre_id,
        date_emprunt=emprunt.date_emprunt
    )
    book.disponible = False
    db.add(db_emprunt)
    db.add(book)
    db.commit()
    db.refresh(db_emprunt)
    return db_emprunt

def return_book(db: Session, emprunt_id: int, return_date: date):
    empl = db.execute(select(models.Emprunt).where(models.Emprunt.id == emprunt_id)).scalars().first()
    if not empl:
        raise ValueError("Emprunt introuvable")
    if empl.date_retour:
        raise ValueError("Livre déjà retourné")

    empl.date_retour = return_date
    book = get_book(db, empl.livre_id)
    if book:
        book.disponible = True
        db.add(book)

    db.add(empl)
    db.commit()
    db.refresh(empl)
    return empl

# 🔹 Récupérer les emprunts d'un utilisateur
def get_user_loans(db: Session, user_id: int):
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")

    # Retourner tous les emprunts liés à cet utilisateur
    return db.query(models.Emprunt).filter(models.Emprunt.utilisateur_id == user_id).all()
