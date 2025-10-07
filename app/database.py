import os
import time
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 🔧 Paramètres PostgreSQL depuis docker-compose
USER = os.getenv("POSTGRES_USER", "admin")
PASSWORD = os.getenv("POSTGRES_PASSWORD", "admin")
HOST = os.getenv("DB_HOST", "db")   
PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "biblio")

# URL de connexion PostgreSQL
DATABASE_URL = "postgresql://admin:admin@db:5432/biblio"

# 🧩 Tentatives de reconnexion (utile si PostgreSQL démarre lentement)
for i in range(10):
    try:
        engine = create_engine(DATABASE_URL, pool_pre_ping=True)
        connection = engine.connect()
        print("✅ Connexion à PostgreSQL réussie !")
        connection.close()
        break
    except Exception as e:
        print(f"⏳ Tentative {i+1}/10 : PostgreSQL pas encore prêt ({e})")
        time.sleep(3)
else:
    raise Exception("❌ Impossible de se connecter à PostgreSQL après 10 tentatives")

# 🧭 Session et Base
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dépendance FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
