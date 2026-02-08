"""
schemas.py - Schémas de validation (Pydantic)
Vérifie que les données envoyées par le client sont correctes
AVANT de les envoyer à la base de données.

Différence models.py vs schemas.py :
- models.py = structure de la TABLE (comment PostgreSQL stocke)
- schemas.py = structure de la REQUÊTE (comment le client envoie/reçoit)
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# === SCHÉMA DE CRÉATION ===
# Ce que le client doit envoyer pour CRÉER un produit (POST)
class ProduitCreate(BaseModel):
    nom: str = Field(
        ...,                          # ... = obligatoire
        min_length=1,                 # Au moins 1 caractère
        max_length=200,               # Maximum 200 caractères
        examples=["MacBook Pro M3"]   # Exemple dans la documentation
    )
    description: Optional[str] = Field(
        None,                         # None = optionnel
        max_length=1000,
        examples=["Ordinateur portable Apple avec puce M3"]
    )
    prix: float = Field(
        ...,
        gt=0,                         # gt = greater than (strictement positif)
        examples=[2499.99]
    )
    categorie: str = Field(
        ...,
        min_length=1,
        max_length=100,
        examples=["Informatique"]
    )
    en_stock: bool = Field(default=True)
    quantite: int = Field(
        default=0,
        ge=0                          # ge = greater or equal (>= 0, pas de stock négatif)
    )


# === SCHÉMA DE MODIFICATION ===
# Ce que le client peut envoyer pour MODIFIER un produit (PUT)
# Tout est optionnel — on ne modifie que ce qu'on veut
class ProduitUpdate(BaseModel):
    nom: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    prix: Optional[float] = Field(None, gt=0)
    categorie: Optional[str] = Field(None, min_length=1, max_length=100)
    en_stock: Optional[bool] = None
    quantite: Optional[int] = Field(None, ge=0)


# === SCHÉMA DE RÉPONSE ===
# Ce que l'API renvoie au client (GET)
# Inclut l'ID et les dates (que le client ne fournit pas, c'est auto-généré)
class ProduitResponse(BaseModel):
    id: int
    nom: str
    description: Optional[str]
    prix: float
    categorie: str
    en_stock: bool
    quantite: int
    date_creation: Optional[datetime]
    date_modification: Optional[datetime]

    # Permet à Pydantic de lire les objets SQLAlchemy
    # Sans ça, Pydantic ne saurait pas convertir un objet Produit en JSON
    model_config = {"from_attributes": True}