from flask import request, jsonify
from app.models.billet import BilletModel


def lister_billets():
    """
    Lister tous les billets
    ---
    tags:
      - Billets
    parameters:
      - name: categorie
        in: query
        type: string
        description: Filtrer par catégorie
      - name: auteur
        in: query
        type: string
        description: Filtrer par auteur (recherche partielle)
      - name: date
        in: query
        type: string
        description: Filtrer par date de création (YYYY-MM-DD)
    responses:
      200:
        description: Liste des billets
    """
    try:
        categorie = request.args.get('categorie')
        auteur    = request.args.get('auteur')
        date      = request.args.get('date')
        billets   = BilletModel.lister(categorie, auteur, date)
        return jsonify({'succes': True, 'total': len(billets), 'donnees': billets}), 200
    except Exception as e:
        return jsonify({'succes': False, 'message': 'Erreur serveur', 'detail': str(e)}), 500


def rechercher_billets():
    """
    Rechercher des billets par titre ou contenu
    ---
    tags:
      - Billets
    parameters:
      - name: query
        in: query
        type: string
        required: true
        description: Texte à rechercher
    responses:
      200:
        description: Billets correspondants
      400:
        description: Paramètre manquant
    """
    try:
        terme = request.args.get('query', '').strip()
        if not terme:
            return jsonify({'succes': False, 'message': 'Le paramètre "query" est obligatoire.'}), 400
        billets = BilletModel.rechercher(terme)
        return jsonify({'succes': True, 'recherche': terme, 'total': len(billets), 'donnees': billets}), 200
    except Exception as e:
        return jsonify({'succes': False, 'message': 'Erreur serveur', 'detail': str(e)}), 500


def obtenir_billet(billet_id):
    """
    Obtenir un billet par son identifiant
    ---
    tags:
      - Billets
    parameters:
      - name: billet_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Détails du billet
      404:
        description: Billet introuvable
    """
    try:
        billet = BilletModel.obtenir(billet_id)
        if not billet:
            return jsonify({'succes': False, 'message': f'Billet #{billet_id} introuvable.'}), 404
        return jsonify({'succes': True, 'donnees': billet}), 200
    except Exception as e:
        return jsonify({'succes': False, 'message': 'Erreur serveur', 'detail': str(e)}), 500


def creer_billet():
    """
    Créer un nouveau billet
    ---
    tags:
      - Billets
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - titre
            - contenu
            - auteur
          properties:
            titre:
              type: string
              example: "Introduction à Python"
            contenu:
              type: string
              example: "Python est un langage polyvalent..."
            auteur:
              type: string
              example: "Marie Dupont"
            categorie:
              type: string
              example: "Programmation"
            etiquettes:
              type: array
              items:
                type: string
              example: ["python", "backend", "api"]
    responses:
      201:
        description: Billet créé avec succès
      400:
        description: Données invalides
    """
    try:
        corps = request.get_json(force=True) or {}
        titre   = (corps.get('titre')   or '').strip()
        contenu = (corps.get('contenu') or '').strip()
        auteur  = (corps.get('auteur')  or '').strip()

        erreurs = []
        if not titre:   erreurs.append('Le titre est obligatoire.')
        if not contenu: erreurs.append('Le contenu est obligatoire.')
        if not auteur:  erreurs.append("L'auteur est obligatoire.")
        if erreurs:
            return jsonify({'succes': False, 'message': ' '.join(erreurs), 'erreurs': erreurs}), 400

        billet = BilletModel.creer(
            titre      = titre,
            contenu    = contenu,
            auteur     = auteur,
            categorie  = corps.get('categorie') or 'Général',
            etiquettes = corps.get('etiquettes') or [],
        )
        return jsonify({'succes': True, 'message': 'Billet créé avec succès.', 'donnees': billet}), 201
    except Exception as e:
        return jsonify({'succes': False, 'message': 'Erreur serveur', 'detail': str(e)}), 500


def modifier_billet(billet_id):
    """
    Modifier un billet existant
    ---
    tags:
      - Billets
    consumes:
      - application/json
    parameters:
      - name: billet_id
        in: path
        type: integer
        required: true
      - in: body
        name: body
        schema:
          type: object
          properties:
            titre:
              type: string
            contenu:
              type: string
            categorie:
              type: string
            etiquettes:
              type: array
              items:
                type: string
    responses:
      200:
        description: Billet modifié avec succès
      404:
        description: Billet introuvable
    """
    try:
        corps = request.get_json(force=True) or {}
        if not corps:
            return jsonify({'succes': False, 'message': 'Aucune donnée fournie.'}), 400

        existant = BilletModel.obtenir(billet_id)
        if not existant:
            return jsonify({'succes': False, 'message': f'Billet #{billet_id} introuvable.'}), 404

        billet = BilletModel.modifier(
            billet_id  = billet_id,
            titre      = corps.get('titre'),
            contenu    = corps.get('contenu'),
            categorie  = corps.get('categorie'),
            etiquettes = corps.get('etiquettes'),
        )
        return jsonify({'succes': True, 'message': 'Billet modifié avec succès.', 'donnees': billet}), 200
    except Exception as e:
        return jsonify({'succes': False, 'message': 'Erreur serveur', 'detail': str(e)}), 500


def supprimer_billet(billet_id):
    """
    Supprimer un billet
    ---
    tags:
      - Billets
    parameters:
      - name: billet_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Billet supprimé avec succès
      404:
        description: Billet introuvable
    """
    try:
        supprime = BilletModel.supprimer(billet_id)
        if not supprime:
            return jsonify({'succes': False, 'message': f'Billet #{billet_id} introuvable.'}), 404
        return jsonify({
            'succes':  True,
            'message': f'Billet "{supprime["titre"]}" supprimé avec succès.',
            'donnees': {'id': supprime['id'], 'titre': supprime['titre']}
        }), 200
    except Exception as e:
        return jsonify({'succes': False, 'message': 'Erreur serveur', 'detail': str(e)}), 500
