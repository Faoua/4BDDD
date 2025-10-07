from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db
from datetime import date

router = APIRouter()

@router.post("/borrow", response_model=schemas.Emprunt)
def borrow(emprunt: schemas.EmpruntCreate, db: Session = Depends(get_db)):
    try:
        res = crud.borrow_book(db, emprunt)
        return res
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/return/{emprunt_id}", response_model=schemas.Emprunt)
def return_book(emprunt_id: int, db: Session = Depends(get_db)):
    try:
        res = crud.return_book(db, emprunt_id, date.today())
        return res
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
