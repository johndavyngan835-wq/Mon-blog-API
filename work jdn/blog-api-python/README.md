# Blog API – Python / Flask

API REST de gestion de billets de blog, développée avec **Python 3**, **Flask** et **Flasgger** (Swagger).

---

## Installation et lancement

### Prérequis
- Python 3.9 ou supérieur
- pip

### Étapes

```bash
# 1. Cloner ou décompresser le projet
cd blog-api-python

# 2. (Optionnel) Créer un environnement virtuel
python -m venv venv
# Windows :
venv\Scripts\activate
# Linux / Mac :
source venv/bin/activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer le serveur
python serveur.py
```

Le serveur démarre sur **http://localhost:5000**

---

## URLs disponibles

| URL | Description |
|-----|-------------|
| `http://localhost:5000` | Interface web |
| `http://localhost:5000/api/docs` | Documentation Swagger UI |
| `http://localhost:5000/api/health` | Vérification de l'état |

---

## Endpoints de l'API

### Base URL : `/api/billets`

| Méthode | Endpoint | Code | Description |
|---------|----------|------|-------------|
| `GET` | `/api/billets` | 200 | Lister (filtres: categorie, auteur, date) |
| `POST` | `/api/billets` | 201 | Créer un billet |
| `GET` | `/api/billets/recherche?query=…` | 200 | Recherche plein texte |
| `GET` | `/api/billets/<id>` | 200 | Obtenir un billet |
| `PUT` | `/api/billets/<id>` | 200 | Modifier un billet |
| `DELETE` | `/api/billets/<id>` | 200 | Supprimer un billet |

### Exemple de création (POST)

```json
{
  "titre": "Introduction à Flask",
  "contenu": "Flask est un micro-framework Python léger et puissant...",
  "auteur": "Marie Dupont",
  "categorie": "Programmation",
  "etiquettes": ["python", "flask", "api"]
}
```

### Codes HTTP

| Code | Signification |
|------|--------------|
| 200 | Succès |
| 201 | Billet créé |
| 400 | Données invalides |
| 404 | Billet introuvable |
| 500 | Erreur serveur |

---

## Structure du projet

```
blog-api-python/
├── serveur.py              ← Point d'entrée
├── requirements.txt        ← Dépendances Python
├── data/
│   └── billets.json        ← Base de données (auto-créée)
├── static/
│   └── index.html          ← Interface web
└── app/
    ├── __init__.py         ← Création de l'app Flask + Swagger
    ├── config/
    │   └── database.py     ← Accès au fichier JSON
    ├── models/
    │   └── billet.py       ← Logique métier
    ├── controllers/
    │   └── billet.py       ← Handlers HTTP
    └── routes/
        └── billets.py      ← Définition des routes
```
