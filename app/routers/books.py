from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import schemas, crud
from app.database import get_db
from app.auth import verify_token

router = APIRouter()

@router.get("/", response_model=List[schemas.Livre])
def list_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return crud.list_books(db, skip=skip, limit=limit)

@router.post("/", response_model=schemas.Livre)
def create_book(book: schemas.LivreCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)

@router.get("/", response_model=List[schemas.Livre])
def list_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_books(db, skip=skip, limit=limit)

@router.get("/search", response_model=List[schemas.Livre])
def search(titre: Optional[str] = Query(None), auteur: Optional[str] = Query(None), genre: Optional[str] = Query(None), db: Session = Depends(get_db)):
    return crud.search_books(db, titre=titre, auteur=auteur, genre=genre)

@router.get("/{book_id}", response_model=schemas.Livre)
def get_book(book_id: int, db: Session = Depends(get_db)):
    b = crud.get_book(db, book_id)
    if not b:
        raise HTTPException(status_code=404, detail="Livre non trouvé")
    return b

#  Modifier un livre
@router.put("/{book_id}", response_model=schemas.Livre)
def update_book(book_id: int, book_update: schemas.LivreCreate, db: Session = Depends(get_db)):
    return crud.update_book(db, book_id, book_update)


#  Supprimer un livre
@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    return crud.delete_book(db, book_id)