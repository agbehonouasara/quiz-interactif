"""module des sauvegarde et du json"""

import json

__author__ = "agbeho_s"


def lire_json(chemin, defaut=None):
    """le fichier export json"""
    try:

        with open(chemin, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Fichier introuvable : {chemin}")
    except json.JSONDecodeError:
        print(f"Fichier JSON invalide ou vide : {chemin}")
    return defaut


def demander_entier(message, minimum, maximum):
    """redemander"""
    while True:
        try:
            valeur = int(input(message))
        except ValueError:
            print("Entre un nombre pour choisir la reponse, pas du texte.")
            continue
        if minimum <= valeur <= maximum:
            return valeur
        print(f"Le nombre doit être entre {minimum} et {maximum}.")


def ecrire_json(chemin, info):
    """sauvegarder le perso"""
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=4, ensure_ascii=False)


