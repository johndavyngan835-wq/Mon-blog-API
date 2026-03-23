import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), '../../data')
DB_FILE  = os.path.join(DATA_DIR, 'billets.json')


def init_db():
    """Initialise le fichier JSON si inexistant."""
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DB_FILE):
        _save({'billets': [], 'prochain_id': 1})
    print(f'[DB] Base de données initialisée : {DB_FILE}')


def _load():
    """Charge le fichier JSON et retourne le dictionnaire."""
    with open(DB_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def _save(data):
    """Sauvegarde le dictionnaire dans le fichier JSON."""
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
