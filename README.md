# 🏪 API de Gestion de Produits

> API REST complète pour gérer un catalogue de produits e-commerce.
> CRUD, recherche, filtrage, pagination — prête pour la production.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Docker](https://img.shields.io/badge/Docker-ready-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 🎯 Contexte métier

**Scénario** : En tant que développeur backend dans une startup e-commerce,
le CTO demande une API pour gérer le catalogue de produits. Les équipes
front-end, mobile et data doivent pouvoir accéder aux données de manière
structurée et documentée.

## 🚀 Endpoints disponibles

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Page d'accueil |
| GET | `/docs` | Documentation interactive (Swagger) |
| POST | `/produits` | Créer un produit |
| GET | `/produits` | Lister les produits (paginé) |
| GET | `/produits/{id}` | Détail d'un produit |
| PUT | `/produits/{id}` | Modifier un produit |
| DELETE | `/produits/{id}` | Supprimer un produit |
| GET | `/produits/recherche?q=...` | Rechercher par nom/description |
| GET | `/produits/categorie/{cat}` | Filtrer par catégorie |
| GET | `/produits/stats` | Statistiques du catalogue |

## 📸 Documentation interactive

L'API génère automatiquement une documentation Swagger accessible sur `/docs` :

![Swagger UI](reports/swagger_screenshot.png)

## 🏗️ Architecture
```
Client (navigateur/mobile) → API FastAPI → PostgreSQL
         ↑                       ↑              ↑
    Requêtes HTTP          Validation       Stockage
    (JSON)                 (Pydantic)       persistant
```

### Structure du code
```
product-management-api/
├── app/
│   ├── __init__.py         # Package Python
│   ├── main.py             # Endpoints (routes)
│   ├── database.py         # Connexion PostgreSQL
│   ├── models.py           # Tables (SQLAlchemy)
│   ├── schemas.py          # Validation (Pydantic)
│   └── crud.py             # Opérations base de données
├── tests/
│   └── test_api.py         # Tests automatisés
├── Dockerfile              # Image Docker
├── docker-compose.yml      # Orchestration multi-conteneurs
├── .env                    # Variables d'environnement (non versionné)
├── requirements.txt
└── README.md
```

### Séparation des responsabilités

| Fichier | Rôle |
|---------|------|
| `main.py` | Reçoit les requêtes, renvoie les réponses |
| `database.py` | Gère la connexion à PostgreSQL |
| `models.py` | Définit la structure des tables |
| `schemas.py` | Valide les données entrantes/sortantes |
| `crud.py` | Exécute les opérations en base |

## 🛠️ Stack technique

- **Framework** : FastAPI (Python)
- **Base de données** : PostgreSQL 16
- **ORM** : SQLAlchemy
- **Validation** : Pydantic v2
- **Serveur** : Uvicorn (ASGI)
- **Conteneurisation** : Docker + Docker Compose

## 🚀 Installation & Utilisation

### Option 1 : En local
```bash
git clone https://github.com/Marco-ai-foundation/product-management-api.git
cd product-management-api

# Installer les dépendances
pip install -r requirements.txt

# Configurer la base de données
# Créer une base "product_db" dans PostgreSQL
# Modifier .env avec vos identifiants

# Lancer l'API
uvicorn app.main:app --reload

# Accéder à la documentation
# http://127.0.0.1:8000/docs
```

### Option 2 : Avec Docker
```bash
docker compose up --build
# L'API est accessible sur http://localhost:8000
```

## 📝 Exemples de requêtes

### Créer un produit
```bash
curl -X POST http://localhost:8000/produits \
  -H "Content-Type: application/json" \
  -d '{"nom": "MacBook Pro", "prix": 2499.99, "categorie": "Informatique"}'
```

### Rechercher un produit
```bash
curl http://localhost:8000/produits/recherche?q=macbook
```

### Filtrer par catégorie
```bash
curl http://localhost:8000/produits/categorie/Informatique
```

## 🔒 Validation des données

Pydantic valide automatiquement toutes les entrées :

- ❌ Prix négatif → Erreur 422
- ❌ Nom vide → Erreur 422
- ❌ Quantité négative → Erreur 422
- ✅ Données valides → Création réussie (201)

## 📚 Ce que j'ai appris

- **API REST** : conception d'endpoints CRUD suivant les conventions REST
- **FastAPI** : framework Python moderne avec documentation auto-générée
- **SQLAlchemy** : ORM pour interagir avec PostgreSQL en Python
- **Pydantic** : validation automatique des données avec schémas typés
- **Architecture en couches** : séparation main / crud / models / schemas
- **Docker** : conteneurisation d'une application multi-services
- **Codes HTTP** : 200, 201, 404, 422 et leur signification

## 🔮 Améliorations possibles

- [ ] Authentification JWT (login/logout)
- [ ] Tests unitaires avec pytest
- [ ] Pagination avancée (curseur, tri)
- [ ] Upload d'images produit
- [ ] Cache Redis pour les requêtes fréquentes
- [ ] CI/CD avec GitHub Actions
- [ ] Déploiement sur Railway / Render

## 👤 Auteur

**Marco** — Étudiant en ingénierie informatique (ESIEA), future spécialisation IA & Data Science.
En recherche d'alternance Data Analyst / Data Scientist.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://www.linkedin.com/in/marc-olivier-rhamdi-emaleu-kakanou-44a954301/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black)](https://github.com/Marco-ai-foundation)