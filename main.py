"""Module du Quizzfy"""

from quiz import Quiz, affich_resm
# import sys
from utils import demander_entier
from bonus.scoreboard import ajouter_au_scoreboard, affich_classemt
from user import enreg_utilisateur, ajout_score, affich_result


__author__ = "agbeho_s"


def choix_theme(quiz):
    """les theme proposer"""
    themes = quiz.themes_dispo()
    for numero, theme in enumerate(themes, start=1):
        print(f"{numero}. {theme}")
    choix = demander_entier("choisir un thème : ", 1, len(themes))
    return themes[choix -1]


def main():
    """le point clé du projet qui regroue tout"""
    quiz = Quiz()
    quiz.charger_questions("data/questions.json")
    if not quiz.questions:
        print("aucune question dispo verifier le data")
        return
    print("Bienvenue dans l'univers de QUIZZLAND !")
    pseudo = ""
    while not pseudo:
        pseudo = input("Entre ton pseudo : ").strip()
    enreg_utilisateur(pseudo)
    print(f"{pseudo} tout commence ici !")

    while True:
        print("\n1. Jouer\n2. Voir mes résultats\n3. Scoreboard\n4. Quitter")
        choix = input("Ton choix : ").strip()
        if choix == "1":
            theme = choix_theme(quiz)
            bonnes, total = quiz.jouer(theme)
            score = affich_resm(bonnes, total)
            ajout_score(pseudo, theme, score)
            ajouter_au_scoreboard(pseudo, theme, score)
            print("\nScore enregistré dans le scoreboard !")
        elif choix == "2":
            affich_result(pseudo)
        elif choix == "3":
            affich_classemt()
        elif choix == "4":
            print("À bientôt byeeee !")
            break
        else:
            print("Choix invalide.")
if __name__ == "__main__":
    try:
        # if "--gui" in sys.argv:
        #     from bonus.interface import main as lancer_fenetre
        #     lancer_fenetre()
        # else:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")


