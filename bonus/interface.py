"""module de l'interface Tkinder"""

import tkinter as tk
from tkinter import messagebox
import tkinter.font as tkfont
from quiz import Quiz
from user import enreg_utilisateur, utilisation
from utils import lire_json

__author__ = "agbeho_s"

POLICE = "Press Start 2P"
POLICE_SECOURS = "Arial"


class Application:
    """la fenetre"""
    def __init__(self, racine):
        """Crée la fenêtre, charge les questions, affiche le premier écran."""
        self.racine = racine
        self.racine.title("Quizzland")
        self.racine.geometry("900x600")
        nom = POLICE if POLICE in tkfont.families(self.racine) else POLICE_SECOURS
        self.f_titre = (nom, 16)
        self.f_texte = (nom, 9)
        self.racine.option_add("*Font", self.f_texte)
        self.quiz = Quiz()
        self.quiz.charger_questions("data/questions.json")
        self.pseudo = ""
        self.cadre = tk.Frame(self.racine)
        self.cadre.pack(expand=True, fill="both", padx=20, pady=20)
        self.ecran_pseudo()

    def vider(self):
        """Supprime tout ce qui est affiché dans le cadre."""
        for widget in self.cadre.winfo_children():
            widget.destroy()

    def ecran_pseudo(self):
        """Écran de saisie du pseudo."""
        self.vider()
        tk.Label(self.cadre, text="QUIZZLAND",
                 font= self.f_titre).pack(pady=15)
        tk.Label(self.cadre, text="Entre ton pseudo :").pack()
        self.saisie = tk.Entry(self.cadre)
        self.saisie.pack(pady=5)
        tk.Button(self.cadre, text="Valider",
                  command=self.valider_pseudo).pack(pady=10)

    def valider_pseudo(self):
        """Vérification du pseudo"""
        pseudo = self.saisie.get().strip()
        if not pseudo:
            messagebox.showwarning("Pseudo", "Entre un pseudo.")
            return
        self.pseudo = pseudo
        enreg_utilisateur(pseudo)
        self.ecran_menu()

    def ecran_menu(self):
        """Menu principal """
        self.vider()
        tk.Label(self.cadre, text=f"Bienvenue {self.pseudo} !",
                 font=(self.f_titre)).pack(pady=20)
        tk.Button(self.cadre, text="Jouer", width=16,
                  command=self.ecran_themes).pack(pady=5)
        tk.Button(self.cadre, text="Mes résultats", width=16,
                  command=self.ecran_resultats).pack(pady=5)
        tk.Button(self.cadre, text="Quitter", width=16,
                  command=self.racine.destroy).pack(pady=5)
        
    def ecran_themes(self):
        """Écran de choix du thème """
        self.vider()
        tk.Label(self.cadre, text="Choisis un thème",
                font=("Arial", 18, "bold")).pack(pady=20)
        for theme in self.quiz.themes_dispo():
            tk.Button(self.cadre, text=theme, width=20,
                      command=lambda t=theme: self.lancer_quiz(t)).pack(pady=5)
        tk.Button(self.cadre, text="Retour", width=20,
                  command=self.ecran_menu).pack(pady=15)

    def lancer_quiz(self, theme):
        """Provisoire : affiche le thème choisi."""
        self.vider()
        tk.Label(self.cadre, text=f"Thème choisi : {theme}").pack(pady=20)
        tk.Button(self.cadre, text="Retour", command=self.ecran_menu).pack()

    def ecran_resultats(self):
        """Écran de l'historique des scores """
        self.vider()
        tk.Label(self.cadre, text="Mes résultats",
                 font=("Arial", 18, "bold")).pack(pady=15)
        users = lire_json(utilisation, {})
        scores = users.get(self.pseudo, {}).get("scores", [])
        if not scores:
            tk.Label(self.cadre, text="Aucun résultat ").pack()
        for s in scores[-10:]:
            tk.Label(self.cadre,
                     text=f"{s['date']} - {s['theme']} : {s['score']:g}/10"
                     ).pack(anchor="w")
        tk.Button(self.cadre, text="Retour", width=20,
                  command=self.ecran_menu).pack(pady=15)


def main():
    """Lance l'application."""
    racine = tk.Tk()
    Application(racine)
    racine.mainloop()


if __name__ == "__main__":
    main()

