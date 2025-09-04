import tkinter as tk
from tkinter import messagebox
import random

class MiniJeuApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Mini Jeux")
        self.master.geometry("400x400")

        self.frame_menu = tk.Frame(master)
        self.frame_menu.pack(pady=50)

        self.label = tk.Label(self.frame_menu, text="Choisissez un jeu", font=("Arial", 16))
        self.label.pack(pady=20)

        self.btn_morpion = tk.Button(self.frame_menu, text="Morpion", width=15, command=self.lancer_morpion)
        self.btn_morpion.pack(pady=10)

        self.btn_pendu = tk.Button(self.frame_menu, text="Pendu", width=15, command=self.lancer_pendu)
        self.btn_pendu.pack(pady=10)

        # Frame pour afficher le jeu actif
        self.frame_jeu = tk.Frame(master)
        self.frame_jeu.pack()

        self.jeu_actif = None

    def clear_frame_jeu(self):
        # Supprime les widgets du frame jeu avant d'en charger un nouveau
        for widget in self.frame_jeu.winfo_children():
            widget.destroy()

    def lancer_morpion(self):
        self.clear_frame_jeu()
        self.jeu_actif = Morpion(self.frame_jeu)

    def lancer_pendu(self):
        self.clear_frame_jeu()
        self.jeu_actif = Pendu(self.frame_jeu)


class Morpion:
    def __init__(self, master):
        self.master = master
        self.tour = "X"  # Le joueur commence
        self.buttons = []
        self.create_widgets()

    def create_widgets(self):
        label = tk.Label(self.master, text="Jeu du Morpion", font=("Arial", 14))
        label.grid(row=0, column=0, columnspan=3, pady=10)

        for i in range(3):
            row_buttons = []
            for j in range(3):
                btn = tk.Button(self.master, text="", font=("Arial", 20), width=5, height=2,
                                command=lambda r=i, c=j: self.jouer(r, c))
                btn.grid(row=i+1, column=j)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

        self.label_info = tk.Label(self.master, text=f"Tour du joueur: {self.tour}")
        self.label_info.grid(row=4, column=0, columnspan=3, pady=10)

        self.btn_restart = tk.Button(self.master, text="Recommencer", command=self.recommencer)
        self.btn_restart.grid(row=5, column=0, columnspan=3, pady=10)

    def jouer(self, ligne, col):
        btn = self.buttons[ligne][col]
        if btn["text"] == "" and not self.fin_jeu():
            btn.config(text=self.tour)
            if self.verifier_victoire():
                messagebox.showinfo("Fin du jeu", f"Le joueur {self.tour} a gagné !")
            elif self.partie_pleine():
                messagebox.showinfo("Fin du jeu", "Match nul !")
            else:
                self.tour = "O" if self.tour == "X" else "X"
                self.label_info.config(text=f"Tour du joueur: {self.tour}")

    def verifier_victoire(self):
        b = self.buttons
        # Lignes, colonnes, diagonales
        for i in range(3):
            if b[i][0]["text"] == b[i][1]["text"] == b[i][2]["text"] != "":
                return True
            if b[0][i]["text"] == b[1][i]["text"] == b[2][i]["text"] != "":
                return True
        if b[0][0]["text"] == b[1][1]["text"] == b[2][2]["text"] != "":
            return True
        if b[0][2]["text"] == b[1][1]["text"] == b[2][0]["text"] != "":
            return True
        return False

    def partie_pleine(self):
        for ligne in self.buttons:
            for btn in ligne:
                if btn["text"] == "":
                    return False
        return True

    def fin_jeu(self):
        return self.verifier_victoire() or self.partie_pleine()

    def recommencer(self):
        for ligne in self.buttons:
            for btn in ligne:
                btn.config(text="")
        self.tour = "X"
        self.label_info.config(text=f"Tour du joueur: {self.tour}")


class Pendu:
    def __init__(self, master):
        self.master = master
        self.mots = ["python", "programmation", "tkinter", "ordinateur", "jeu", "developpeur"]
        self.mot = random.choice(self.mots)
        self.lettres_trouvees = set()
        self.chances = 8

        self.create_widgets()

    def create_widgets(self):
        self.label_title = tk.Label(self.master, text="Jeu du Pendu", font=("Arial", 14))
        self.label_title.pack(pady=10)

        self.label_mot = tk.Label(self.master, text=self.mot_cache(), font=("Consolas", 24))
        self.label_mot.pack(pady=10)

        self.label_info = tk.Label(self.master, text=f"Chances restantes : {self.chances}")
        self.label_info.pack(pady=5)

        self.entry_lettre = tk.Entry(self.master, width=5, font=("Arial", 18))
        self.entry_lettre.pack(pady=5)
        self.entry_lettre.focus()

        self.btn_tenter = tk.Button(self.master, text="Proposer", command=self.tenter_lettre)
        self.btn_tenter.pack(pady=5)

        self.btn_restart = tk.Button(self.master, text="Recommencer", command=self.recommencer)
        self.btn_restart.pack(pady=10)

    def mot_cache(self):
        return " ".join([lettre if lettre in self.lettres_trouvees else "_" for lettre in self.mot])

    def tenter_lettre(self):
        lettre = self.entry_lettre.get().lower()
        self.entry_lettre.delete(0, tk.END)

        if len(lettre) != 1 or not lettre.isalpha():
            messagebox.showwarning("Erreur", "Veuillez entrer une seule lettre valide.")
            return

        if lettre in self.lettres_trouvees:
            messagebox.showinfo("Info", f"Vous avez déjà trouvé la lettre '{lettre}'.")
            return

        if lettre in self.mot:
            self.lettres_trouvees.add(lettre)
            self.label_mot.config(text=self.mot_cache())

            if all(l in self.lettres_trouvees for l in self.mot):
                messagebox.showinfo("Félicitations", "Vous avez gagné !")
        else:
            self.chances -= 1
            self.label_info.config(text=f"Chances restantes : {self.chances}")
            if self.chances == 0:
                messagebox.showinfo("Perdu", f"Vous avez perdu. Le mot était : {self.mot}")
                self.fin_partie()

    def fin_partie(self):
        self.entry_lettre.config(state=tk.DISABLED)
        self.btn_tenter.config(state=tk.DISABLED)

    def recommencer(self):
        self.mot = random.choice(self.mots)
        self.lettres_trouvees = set()
        self.chances = 8
        self.label_mot.config(text=self.mot_cache())
        self.label_info.config(text=f"Chances restantes : {self.chances}")
        self.entry_lettre.config(state=tk.NORMAL)
        self.btn_tenter.config(state=tk.NORMAL)
        self.entry_lettre.focus()


if __name__ == "__main__":
    root = tk.Tk()
    app = MiniJeuApp(root)
    root.mainloop()
