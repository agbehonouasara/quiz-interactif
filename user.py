"""module des utilsateur"""

from datetime import date
from utils import lire_json, ecrire_json

__author__ = "agbeho_s"


utilisation = "data/utilisateurs.json"


def enreg_utilisateur(pseudo):
    """ajouter des pseudo"""
    users = lire_json(utilisation, {})
    if pseudo not in users:
        users[pseudo] = {"scores": []}
    ecrire_json(utilisation, users)


def ajout_score(pseudo, theme, score):
    """ajout du score"""
    users = lire_json(utilisation, {})
    users.setdefault(pseudo, {"scores": []})["scores"].append(
        {"theme": theme, "score": score, "date": str(date.today())}
    )
    ecrire_json(utilisation, users)


def affich_result(pseudo):
    """afficher l'historique"""
    users = lire_json(utilisation)
    scores = users.get(pseudo, {}).get("scores", [])
    if not scores:
        print("Aucun résultat pour le moment.")
        return
    for s in scores:
        print(f"{s['date']} - {s['theme']} : {s['score']}%")
