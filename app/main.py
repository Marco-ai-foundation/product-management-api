"""
main.py - Point d'entrée de l'API FastAPI
Définit tous les endpoints (routes) de l'API
"""

from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List

from app.database import engine, get_db, Base
from app.schemas import ProduitCreate, ProduitUpdate, ProduitResponse
from app import crud

# === CRÉATION DES TABLES ===
# Au démarrage, SQLAlchemy crée les tables dans PostgreSQL
# si elles n'existent pas encore
Base.metadata.create_all(bind=engine)

# === INITIALISATION DE L'API ===
app = FastAPI(
    title="API Gestion de Produits",
    description="API REST complète pour gérer un catalogue de produits e-commerce. "
                "CRUD, recherche, filtrage par catégorie, pagination.",
    version="1.0.0",
)


# ============================================================
# ENDPOINT : Page d'accueil
# ============================================================
@app.get("/")
def accueil():
    """
    Page d'accueil de l'API.

    @app.get("/") signifie :
    - Quand quelqu'un fait un GET sur "/"
    - Exécute cette fonction
    - Renvoie le résultat en JSON
    """
    return {
        "message": "Bienvenue sur l'API de Gestion de Produits 🏪",
        "documentation": "/docs",
        "endpoints": {
            "GET /produits": "Liste tous les produits",
            "GET /produits/{id}": "Détail d'un produit",
            "POST /produits": "Créer un produit",
            "PUT /produits/{id}": "Modifier un produit",
            "DELETE /produits/{id}": "Supprimer un produit",
            "GET /produits/recherche": "Rechercher des produits",
            "GET /produits/categorie/{categorie}": "Filtrer par catégorie",
        }
    }


# ============================================================
# CREATE — POST /produits
# ============================================================
@app.post("/produits", response_model=ProduitResponse, status_code=201)
def creer_un_produit(produit: ProduitCreate, db: Session = Depends(get_db)):
    """
    Crée un nouveau produit dans le catalogue.

    - produit: ProduitCreate → FastAPI valide automatiquement les données
      grâce au schéma Pydantic. Si le prix est négatif → erreur 422.
    - db: Session = Depends(get_db) → FastAPI ouvre une session DB
      automatiquement et la ferme après.
    - response_model=ProduitResponse → la réponse sera formatée selon ce schéma
    - status_code=201 → code HTTP "Created" (standard REST)
    """
    return crud.creer_produit(db=db, produit=produit)


# ============================================================
# READ — GET /produits
# ============================================================
@app.get("/produits", response_model=List[ProduitResponse])
def lister_produits(
        skip: int = Query(default=0, ge=0, description="Nombre de produits à sauter"),
        limit: int = Query(default=20, ge=1, le=100, description="Nombre max de produits"),
        db: Session = Depends(get_db),
):
    """
    Liste tous les produits avec pagination.

    Exemples :
    - GET /produits → les 20 premiers
    - GET /produits?skip=20&limit=20 → produits 21 à 40 (page 2)
    - GET /produits?limit=5 → les 5 premiers seulement

    Query() permet de documenter et valider les paramètres d'URL
    """
    produits = crud.get_produits(db, skip=skip, limit=limit)
    return produits


# ============================================================
# READ — GET /produits/stats
# ============================================================
@app.get("/produits/stats")
def statistiques(db: Session = Depends(get_db)):
    """
    Statistiques du catalogue.
    Utile pour le dashboard ou le monitoring.
    """
    total = crud.compter_produits(db)
    return {
        "total_produits": total,
        "message": f"{total} produits dans le catalogue"
    }


# ============================================================
# READ — GET /produits/recherche
# ============================================================
@app.get("/produits/recherche", response_model=List[ProduitResponse])
def rechercher(
        q: str = Query(..., min_length=1, description="Terme de recherche"),
        skip: int = Query(default=0, ge=0),
        limit: int = Query(default=20, ge=1, le=100),
        db: Session = Depends(get_db),
):
    """
    Recherche de produits par nom ou description.

    Exemple : GET /produits/recherche?q=macbook
    Cherche "macbook" dans le nom ET la description
    """
    return crud.rechercher_produits(db, recherche=q, skip=skip, limit=limit)


# ============================================================
# READ — GET /produits/categorie/{categorie}
# ============================================================
@app.get("/produits/categorie/{categorie}", response_model=List[ProduitResponse])
def produits_par_categorie(
        categorie: str,
        skip: int = Query(default=0, ge=0),
        limit: int = Query(default=20, ge=1, le=100),
        db: Session = Depends(get_db),
):
    """
    Filtre les produits par catégorie.

    Exemple : GET /produits/categorie/Informatique
    """
    return crud.get_produits_par_categorie(db, categorie=categorie, skip=skip, limit=limit)


# ============================================================
# READ — GET /produits/{produit_id}
# ============================================================
@app.get("/produits/{produit_id}", response_model=ProduitResponse)
def detail_produit(produit_id: int, db: Session = Depends(get_db)):
    """
    Récupère le détail d'un produit par son ID.

    HTTPException(404) = "Not Found"
    Si le produit n'existe pas, on renvoie une erreur 404
    C'est le standard REST — comme quand tu vas sur une page web qui n'existe pas
    """
    produit = crud.get_produit(db, produit_id=produit_id)
    if produit is None:
        raise HTTPException(
            status_code=404,
            detail=f"Produit avec l'ID {produit_id} non trouvé"
        )
    return produit


# ============================================================
# UPDATE — PUT /produits/{produit_id}
# ============================================================
@app.put("/produits/{produit_id}", response_model=ProduitResponse)
def modifier_un_produit(
        produit_id: int,
        produit_update: ProduitUpdate,
        db: Session = Depends(get_db),
):
    """
    Modifie un produit existant.

    On peut modifier un seul champ ou plusieurs :
    PUT /produits/42  {"prix": 1999.99}  → ne change que le prix
    PUT /produits/42  {"nom": "MacBook Air", "prix": 1299}  → change nom + prix
    """
    produit = crud.modifier_produit(db, produit_id=produit_id, produit_update=produit_update)
    if produit is None:
        raise HTTPException(
            status_code=404,
            detail=f"Produit avec l'ID {produit_id} non trouvé"
        )
    return produit


# ============================================================
# DELETE — DELETE /produits/{produit_id}
# ============================================================
@app.delete("/produits/{produit_id}")
def supprimer_un_produit(produit_id: int, db: Session = Depends(get_db)):
    """
    Supprime un produit du catalogue.

    Renvoie un message de confirmation ou une erreur 404.
    """
    success = crud.supprimer_produit(db, produit_id=produit_id)
    if not success:
        raise HTTPException(
            status_code=404,
            detail=f"Produit avec l'ID {produit_id} non trouvé"
        )
    return {"message": f"Produit {produit_id} supprimé avec succès ✅"}