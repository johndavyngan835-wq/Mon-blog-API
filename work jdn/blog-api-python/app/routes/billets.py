from flask import Blueprint
from app.controllers.billet import (
    lister_billets,
    rechercher_billets,
    obtenir_billet,
    creer_billet,
    modifier_billet,
    supprimer_billet,
)

billets_bp = Blueprint('billets', __name__)

# IMPORTANT : /recherche doit être déclaré AVANT /<int:billet_id>
# pour éviter que Flask interprète "recherche" comme un entier
billets_bp.add_url_rule('/recherche',          view_func=rechercher_billets, methods=['GET'])
billets_bp.add_url_rule('/',                   view_func=lister_billets,    methods=['GET'])
billets_bp.add_url_rule('/',                   view_func=creer_billet,      methods=['POST'])
billets_bp.add_url_rule('/<int:billet_id>',    view_func=obtenir_billet,    methods=['GET'])
billets_bp.add_url_rule('/<int:billet_id>',    view_func=modifier_billet,   methods=['PUT'])
billets_bp.add_url_rule('/<int:billet_id>',    view_func=supprimer_billet,  methods=['DELETE'])
