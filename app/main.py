from fastapi import FastAPI
from app.database import Base, engine
from app.routers import users, books, borrows

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bibliothèque API")

app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(books.router, prefix="/books", tags=["books"])
app.include_router(borrows.router, prefix="/borrows", tags=["borrows"])

@app.get("/")
def root():
    return {"message": "Bibliothèque API — rendez-vous sur /docs"}
