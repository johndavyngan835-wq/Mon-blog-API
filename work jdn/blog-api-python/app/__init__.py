import os
from flask import Flask, jsonify
from flask_cors import CORS
from flasgger import Swagger

from app.config.database import init_db
from app.routes.billets import billets_bp

# ── Création de l'application ──────────────────────────────────────────────────
app = Flask(__name__, static_folder='../static')
CORS(app)

# ── Configuration Swagger / Flasgger ──────────────────────────────────────────
swagger_config = {
    'headers': [],
    'specs': [
        {
            'endpoint':    'apispec',
            'route':       '/api/docs.json',
            'rule_filter': lambda rule: True,
            'model_filter': lambda tag: True,
        }
    ],
    'static_url_path': '/flasgger_static',
    'swagger_ui':      True,
    'specs_route':     '/api/docs',
}

swagger_template = {
    'swagger':  '2.0',
    'info': {
        'title':       'Blog API – Python / Flask',
        'description': 'API REST de gestion de billets de blog (CRUD + recherche + Swagger)',
        'version':     '1.0.0',
        'contact':     {'name': 'Support', 'email': 'support@blog-api.com'},
    },
    'basePath': '/',
    'consumes': ['application/json'],
    'produces': ['application/json'],
}

Swagger(app, config=swagger_config, template=swagger_template)

# ── Initialisation de la base de données ──────────────────────────────────────
init_db()

# ── Enregistrement des routes ─────────────────────────────────────────────────
app.register_blueprint(billets_bp, url_prefix='/api/billets')

# ── Page d'accueil (interface web statique) ───────────────────────────────────
@app.route('/')
def index():
    return app.send_static_file('index.html')

# ── Health check ──────────────────────────────────────────────────────────────
@app.get('/api/health')
def health():
    from datetime import datetime, timezone
    return jsonify({
        'succes':    True,
        'message':   'API opérationnelle',
        'version':   '1.0.0',
        'horodatage': datetime.now(timezone.utc).isoformat(),
    }), 200

# ── Gestionnaire 404 ──────────────────────────────────────────────────────────
@app.errorhandler(404)
def not_found(e):
    return jsonify({'succes': False, 'message': 'Route introuvable'}), 404

# ── Gestionnaire 500 ──────────────────────────────────────────────────────────
@app.errorhandler(500)
def server_error(e):
    return jsonify({'succes': False, 'message': 'Erreur interne du serveur'}), 500
