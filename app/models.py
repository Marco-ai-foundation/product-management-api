"""
models.py - Définition des tables de la base de données
Chaque classe = une table dans PostgreSQL
"""

from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from sqlalchemy.sql import func
from app.database import Base


class Produit(Base):
    """
    Table 'produits' dans PostgreSQL.

    Chaque attribut = une colonne dans la table.
    C'est comme définir les colonnes d'un fichier Excel,
    mais avec des types stricts et des contraintes.
    """

    # Nom de la table dans PostgreSQL
    __tablename__ = "produits"

    # === COLONNES ===

    # ID : identifiant unique, généré automatiquement
    # primary_key = c'est la clé qui identifie chaque produit de manière unique
    # index = crée un index pour accélérer les recherches (comme un index de livre)
    id = Column(Integer, primary_key=True, index=True)

    # Nom du produit : texte, obligatoire (nullable=False)
    nom = Column(String(200), nullable=False, index=True)

    # Description : texte optionnel
    description = Column(String(1000), nullable=True)

    # Prix : nombre décimal, obligatoire
    prix = Column(Float, nullable=False)

    # Catégorie : texte, obligatoire (ex: "Informatique", "Alimentaire")
    categorie = Column(String(100), nullable=False, index=True)

    # En stock : vrai/faux, par défaut True
    en_stock = Column(Boolean, default=True)

    # Quantité en stock
    quantite = Column(Integer, default=0)

    # Date de création : remplie automatiquement par PostgreSQL
    # func.now() = "quelle heure est-il maintenant ?"
    date_creation = Column(DateTime(timezone=True), server_default=func.now())

    # Date de dernière modification
    date_modification = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        """Affichage lisible quand on print un produit."""
        return f"<Produit(id={self.id}, nom='{self.nom}', prix={self.prix}€)>"