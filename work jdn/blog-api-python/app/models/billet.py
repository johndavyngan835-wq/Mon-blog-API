from datetime import datetime, timezone
from app.config.database import _load, _save


def _maintenant():
    """Retourne la date et l'heure courantes en ISO 8601."""
    return datetime.now(timezone.utc).isoformat()


class BilletModel:

    @staticmethod
    def lister(categorie=None, auteur=None, date=None):
        """Retourne tous les billets avec filtres optionnels."""
        db = _load()
        billets = db['billets']

        if categorie:
            billets = [b for b in billets
                       if b['categorie'].lower() == categorie.lower()]
        if auteur:
            billets = [b for b in billets
                       if auteur.lower() in b['auteur'].lower()]
        if date:
            billets = [b for b in billets
                       if b.get('date_creation', '').startswith(date)]

        # Tri du plus récent au plus ancien
        billets.sort(key=lambda b: b.get('date_creation', ''), reverse=True)
        return billets

    @staticmethod
    def obtenir(billet_id):
        """Retourne un billet par son identifiant, ou None."""
        db = _load()
        for b in db['billets']:
            if b['id'] == int(billet_id):
                return b
        return None

    @staticmethod
    def creer(titre, contenu, auteur, categorie='Général', etiquettes=None):
        """Crée un nouveau billet et le persiste."""
        db  = _load()
        now = _maintenant()
        billet = {
            'id':                 db['prochain_id'],
            'titre':              titre.strip(),
            'contenu':            contenu.strip(),
            'auteur':             auteur.strip(),
            'categorie':          (categorie or 'Général').strip(),
            'etiquettes':         [t.strip() for t in (etiquettes or []) if t.strip()],
            'date_creation':      now,
            'date_modification':  now,
        }
        db['billets'].append(billet)
        db['prochain_id'] += 1
        _save(db)
        return billet

    @staticmethod
    def modifier(billet_id, titre=None, contenu=None, categorie=None, etiquettes=None):
        """Met à jour les champs fournis d'un billet existant."""
        db = _load()
        for i, b in enumerate(db['billets']):
            if b['id'] == int(billet_id):
                if titre     is not None: b['titre']      = titre.strip()
                if contenu   is not None: b['contenu']    = contenu.strip()
                if categorie is not None: b['categorie']  = categorie.strip()
                if etiquettes is not None:
                    b['etiquettes'] = [t.strip() for t in etiquettes if t.strip()]
                b['date_modification'] = _maintenant()
                db['billets'][i] = b
                _save(db)
                return b
        return None

    @staticmethod
    def supprimer(billet_id):
        """Supprime un billet et retourne l'objet supprimé, ou None."""
        db = _load()
        for i, b in enumerate(db['billets']):
            if b['id'] == int(billet_id):
                supprime = db['billets'].pop(i)
                _save(db)
                return supprime
        return None

    @staticmethod
    def rechercher(terme):
        """Recherche plein texte dans le titre et le contenu."""
        db  = _load()
        mot = terme.lower()
        resultats = [
            b for b in db['billets']
            if mot in b['titre'].lower() or mot in b['contenu'].lower()
        ]
        resultats.sort(key=lambda b: b.get('date_creation', ''), reverse=True)
        return resultats
