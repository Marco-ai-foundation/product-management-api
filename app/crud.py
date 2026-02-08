"""
crud.py - Opérations CRUD (Create, Read, Update, Delete)
Chaque fonction fait UNE opération en base de données.
C'est la couche entre l'API (main.py) et la base (database.py).
"""

from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models import Produit
from app.schemas import ProduitCreate, ProduitUpdate


# ============================================================
# CREATE — Créer un nouveau produit
# ============================================================
def creer_produit(db: Session, produit: ProduitCreate):
    """
    Crée un produit dans la base de données.

    1. Convertit le schéma Pydantic en objet SQLAlchemy
    2. L'ajoute à la session (comme un panier)
    3. Commit = sauvegarde définitive dans PostgreSQL
    4. Refresh = recharge l'objet avec l'ID auto-généré
    """
    # model_dump() convertit l'objet Pydantic en dictionnaire
    # ** "déballe" le dictionnaire en arguments : nom="MacBook", prix=2499...
    db_produit = Produit(**produit.model_dump())

    db.add(db_produit)  # Ajoute au panier (pas encore sauvé)
    db.commit()  # Sauvegarde en base (irréversible)
    db.refresh(db_produit)  # Recharge avec l'ID généré par PostgreSQL

    return db_produit


# ============================================================
# READ — Lire les produits
# ============================================================
def get_produit(db: Session, produit_id: int):
    """
    Récupère UN produit par son ID.

    .filter() = la clause WHERE en SQL
    Équivalent : SELECT * FROM produits WHERE id = 42
    .first() = renvoie le premier résultat (ou None si pas trouvé)
    """
    return db.query(Produit).filter(Produit.id == produit_id).first()


def get_produits(db: Session, skip: int = 0, limit: int = 20):
    """
    Récupère une LISTE de produits avec pagination.

    skip = combien de produits sauter (pour la pagination)
    limit = combien de produits renvoyer maximum

    Exemple : skip=20, limit=20 → produits 21 à 40 (page 2)

    Équivalent SQL : SELECT * FROM produits OFFSET 20 LIMIT 20
    """
    return db.query(Produit).offset(skip).limit(limit).all()


def get_produits_par_categorie(db: Session, categorie: str, skip: int = 0, limit: int = 20):
    """
    Récupère les produits d'une catégorie spécifique.

    .ilike() = recherche insensible à la casse
    "informatique" trouvera "Informatique" et "INFORMATIQUE"
    Le % = wildcard (comme * en recherche de fichiers)
    """
    return (
        db.query(Produit)
        .filter(Produit.categorie.ilike(f"%{categorie}%"))
        .offset(skip)
        .limit(limit)
        .all()
    )


def rechercher_produits(db: Session, recherche: str, skip: int = 0, limit: int = 20):
    """
    Recherche dans le nom ET la description.

    or_() = opérateur OU en SQL
    Cherche si le terme apparaît dans le nom OU dans la description

    Équivalent SQL :
    SELECT * FROM produits
    WHERE nom ILIKE '%macbook%' OR description ILIKE '%macbook%'
    """
    return (
        db.query(Produit)
        .filter(
            or_(
                Produit.nom.ilike(f"%{recherche}%"),
                Produit.description.ilike(f"%{recherche}%"),
            )
        )
        .offset(skip)
        .limit(limit)
        .all()
    )


def compter_produits(db: Session):
    """Compte le nombre total de produits."""
    return db.query(Produit).count()


# ============================================================
# UPDATE — Modifier un produit existant
# ============================================================
def modifier_produit(db: Session, produit_id: int, produit_update: ProduitUpdate):
    """
    Modifie un produit existant.

    1. On récupère le produit en base
    2. On ne modifie QUE les champs envoyés (pas None)
    3. On sauvegarde

    exclude_unset=True = ignore les champs que le client n'a pas envoyés
    Comme ça, si tu veux juste changer le prix, tu envoies {"prix": 1999}
    et le nom, la description, etc. restent inchangés
    """
    db_produit = get_produit(db, produit_id)

    if db_produit is None:
        return None

    # model_dump(exclude_unset=True) = ne garde que les champs envoyés
    donnees_update = produit_update.model_dump(exclude_unset=True)

    for champ, valeur in donnees_update.items():
        # setattr = modifie un attribut de l'objet dynamiquement
        # setattr(produit, "prix", 1999) équivaut à produit.prix = 1999
        setattr(db_produit, champ, valeur)

    db.commit()
    db.refresh(db_produit)

    return db_produit


# ============================================================
# DELETE — Supprimer un produit
# ============================================================
def supprimer_produit(db: Session, produit_id: int):
    """
    Supprime un produit par son ID.

    Renvoie True si supprimé, False si le produit n'existait pas.
    """
    db_produit = get_produit(db, produit_id)

    if db_produit is None:
        return False

    db.delete(db_produit)
    db.commit()

    return True