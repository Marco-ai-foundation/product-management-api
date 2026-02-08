"""
database.py - Connexion à la base de données PostgreSQL
C'est le fichier qui établit le pont entre Python et PostgreSQL
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

# Charge les variables depuis le fichier .env
load_dotenv()

# Récupère l'URL de connexion depuis .env
# Format : postgresql://utilisateur:motdepasse@adresse:port/nom_de_la_base
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/product_db")

# === LE MOTEUR (Engine) ===
# C'est lui qui gère la connexion physique à PostgreSQL
# Imagine : c'est le câble entre ton code Python et la base de données
engine = create_engine(DATABASE_URL)

# === LA SESSION ===
# Une session = une "conversation" avec la base de données
# Tu ouvres une session, tu fais tes opérations, tu fermes
# Comme ouvrir un fichier Excel, modifier, sauvegarder, fermer
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# === LA BASE ===
# C'est le "parent" de tous tes modèles (tables)
# Chaque table qu'on créera héritera de Base
Base = declarative_base()


def get_db():
    """
    Fonction qui crée une session et la ferme automatiquement.
    FastAPI appellera cette fonction à chaque requête.

    C'est comme un serveur de restaurant qui :
    1. Prend un plateau (ouvre la session)
    2. Sert le client (fait les opérations)
    3. Range le plateau (ferme la session)
    """
    db = SessionLocal()
    try:
        yield db  # "yield" = donne la session à celui qui la demande
    finally:
        db.close()  # Toujours fermer, même si erreur