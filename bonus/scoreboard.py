"""scoreboard"""

import csv
import os
from datetime import date

__author__ = "agbeho_s"


scoreboard = "bonus/scoreboard.csv"
ENTETE = ["utilisateur", "Theme", "Score", "Date"]


def ajouter_au_scoreboard(pseudo, theme, note):
    """ajouter une partie cvs"""
    nouveau = (
        not os.path.exists(scoreboard)
        or os.path.getsize(scoreboard) == 0
    )
    os.makedirs(os.path.dirname(scoreboard), exist_ok=True)
    with open(
        scoreboard, "a", encoding="utf-8", newline=""
    ) as f:
        writer = csv.writer(f)
        if nouveau:
            writer.writerow(ENTETE)
        writer.writerow([pseudo, theme, note, str(date.today())])


def lire_scoreboard():
    """renvoie tout"""
    if not os.path.exists(scoreboard):
        return[]
    with open(scoreboard, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def classement(top = 10):
    """les top meilleurs partie"""
    parties = lire_scoreboard()
    parties_triees = sorted(
        parties,
        key=lambda partie: float(partie["Score"]),
        reverse=True,
    )
    return parties_triees[:top]


def affich_classemt():
    """le classement"""
    parties = classement()
    if not parties:
        print("le classement est vide passer plus tard")
        return
    print("\n--- Classemento ---")
    for numero, partie in enumerate(parties, start=1):
        print(
            f"{numero}. {partie['pseudo']} - "
            f"{partie['Theme']} : {partie['Score']}/10"
            f"( {partie['Date']} )"
        )
