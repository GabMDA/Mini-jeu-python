import tkinter as tk
from tkinter import messagebox

# Classe CompteBancaire (version simplifiée pour test)
class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0.0):
        self.titulaire = titulaire
        self.__solde = solde_initial if solde_initial >= 0 else 0.0

    @property
    def solde(self):
        return self.__solde

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant

    def __str__(self):
        return f"Compte de {self.titulaire} - Solde: {self.__solde:.2f}€"

    __repr__ = __str__

# Interface graphique
class InterfaceBanque:
    def __init__(self, master):
        self.master = master
        self.master.title("Accès au compte bancaire")

        # Compte de test
        self.compte = CompteBancaire("Alice", 1000)
        self.code_secret = "1234"
        self.acces_autorise = False

        # Interface de saisie du code
        self.label_code = tk.Label(master, text="Entrez le code secret :")
        self.label_code.pack()

        self.entry_code = tk.Entry(master, show="*")
        self.entry_code.pack()

        self.btn_verifier = tk.Button(master, text="Déverrouiller", command=self.verifier_code)
        self.btn_verifier.pack()

        self.label_info = tk.Label(master, text="", fg="green")
        self.label_info.pack()

        # Zone d'opérations (cachée au départ)
        self.frame_ops = tk.Frame(master)
        self.btn_depot = tk.Button(self.frame_ops, text="Déposer 100€", command=self.deposer)
        self.btn_retrait = tk.Button(self.frame_ops, text="Retirer 50€", command=self.retirer)
        self.label_solde = tk.Label(self.frame_ops, text="")

    def verifier_code(self):
        code_saisi = self.entry_code.get()
        if code_saisi == self.code_secret:
            self.acces_autorise = True
            self.label_info.config(text="Accès autorisé.", fg="green")
            self.afficher_operations()
        else:
            self.label_info.config(text="Code incorrect.", fg="red")

    def afficher_operations(self):
        self.label_solde.config(text=str(self.compte))
        self.label_solde.pack()
        self.btn_depot.pack()
        self.btn_retrait.pack()
        self.frame_ops.pack()

    def deposer(self):
        self.compte.deposer(100)
        self.label_solde.config(text=str(self.compte))

    def retirer(self):
        if self.compte.solde >= 50:
            self.compte.retirer(50)
            self.label_solde.config(text=str(self.compte))
        else:
            messagebox.showwarning("Solde insuffisant", "Vous n'avez pas assez d'argent.")

if __name__ == "__main__":
    root = tk.Tk()
    app = InterfaceBanque(root)
    root.mainloop()

