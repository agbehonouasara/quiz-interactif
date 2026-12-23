"""Module du quizz """

from utils import lire_json, demander_entier
import sys
import select
import signal

__author__ = "agbeho_s"


class Question:
    """le module de définition et gestion des fichier"""
    def __init__(self, id_question, theme, question, options, reponse):
        """la base du fichier"""
        self.id_question = id_question
        self.theme = theme
        self.question = question
        self.options = options
        self.reponse = reponse

    def est_correcte(self, reponse_user):
        """verification de réponse"""
        self.reponse_user = reponse_user
        return reponse_user == self.reponse

    def afficher(self):
        """afficher la question"""
        print(self.question)
        for numero, option in enumerate(self.options, start=1):
            print(f"{numero}. {option}")


class Quiz:
    """represente un ensemble de question"""
    def __init__(self):
        """la base du fichier"""
        self.questions = []

    def charger_questions(self, chemin):
        """charger"""
        for d in lire_json(chemin):
            self.questions.append(
                Question(d["id"], d["theme"], d["question"],
                         d["options"], d["reponse"])
            )

    def themes_dispo(self):
        """la liste des thèmes"""
        return sorted({q.theme for q in self.questions})

    def filtre_par_themes(self, theme):
        """la liste trier des themes"""
        return [q for q in self.questions if q.theme == theme]

    def jouer(self, theme):
        """Pose les questions du thème et renvoie"""
        questions_theme = self.filtre_par_themes(theme)
        total = len(questions_theme)
        bonnes = 0
        for numero, question in enumerate(questions_theme, start=1):
            print(f"\nQuestion {numero}/{total}")
            question.afficher()
            choix = lire_reponse_avec_sec(10)
            if choix is None:
                print(f"Temps écoulé ! La bonne réponse était : {question.reponse}")
                continue
            try:
                choix = int(choix)
                if choix < 1 or choix > len(question.options):
                    print("Choix invalide !")
                    continue
            except ValueError:
                print("Réponse invalide !")
                continue
            reponse = question.options[choix - 1]
            if question.est_correcte(reponse):
                print("Correct BRAVO!")
                bonnes += 1
            else:
                print(f"Faux BRUUHHHH. La bonne réponse était : {question.reponse}, essaie une autre fois !")
        return bonnes, total

    


def affich_resm(bonnes, total):
    """le résumé du quizz"""
    note = round(bonnes / total * 10, 1)
    print("\n--- Résumé ---")
    print(f"Bonnes réponses ouuuuuhhh : {bonnes}")
    print(f"Mauvaises réponses  bruuuuhhh : {total - bonnes}")
    print(f"Note : {note:g}/10")
    return note


def lire_reponse_avec_sec(secondes=20):
    """timer"""
    print(f"Tu as {secondes} sec pour répondre !")

    sys.stdout.write("Ta réponse : ")
    sys.stdout.flush()
    pret, _, _ = select.select([sys.stdin], [], [], secondes)
    if pret:
        return sys.stdin.readline().strip()
    print("\nTemps écoulé !")
    return None