"""Module du quizz """

import sys
import time

from utils import lire_json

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


def _lire_console_windows(secondes):
    """Lit les touches sans bloquer en attendant la touche Entrée."""
    import msvcrt

    fin = time.monotonic() + secondes
    saisie = []
    while True:
        reste = fin - time.monotonic()
        if reste <= 0:
            return None
        if not msvcrt.kbhit():
            time.sleep(min(0.02, reste))
            continue

        touche = msvcrt.getwch()
        if touche in ("\x00", "\xe0"):
            msvcrt.getwch()  # Deuxième code des touches spéciales.
        elif touche in ("\r", "\n"):
            return "".join(saisie).strip()
        elif touche == "\x03":
            raise KeyboardInterrupt
        elif touche == "\b":
            if saisie:
                saisie.pop()
                print("\b \b", end="", flush=True)
        elif touche.isprintable():
            saisie.append(touche)
            print(touche, end="", flush=True)


def lire_reponse_avec_sec(secondes=10):
    """Renvoie la réponse validée ou None à l'expiration du délai."""
    print(f"Tu as {secondes} sec pour répondre !")
    print("Ta réponse : ", end="", flush=True)
    if sys.platform == "win32":
        if not sys.stdin.isatty():
            return input().strip()
        reponse = _lire_console_windows(secondes)
        print()
        return reponse

    import select

    pret, _, _ = select.select([sys.stdin], [], [], secondes)
    if pret:
        return input().strip()
    if sys.stdin.isatty():
        import termios

        # Évite de reporter une réponse inachevée sur la question suivante.
        termios.tcflush(sys.stdin, termios.TCIFLUSH)
    print()
    return None
