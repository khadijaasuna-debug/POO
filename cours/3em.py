class Cours:

    def __init__(self, titre, capacite):

        self.titre = titre

        self.capacite = capacite

        self.inscrits = []

    def ajouter_etudiant(self, etudiant):

        if len(self.inscrits) < self.capacite:

            self.inscrits.append(etudiant)

            print(f"{etudiant.nom} inscrit au cours {self.titre}")

        else:

            print("Erreur : cours plein")

    def afficher_etudiants(self):

        print("Étudiants inscrits dans", self.titre, ":")

        for e in self.inscrits:

            print("-", e.nom)

class Etudiant:

    def __init__(self,nom, matricule):

        self.nom = nom

        self.matricule = matricule

        self.cours = []

    def inscrire(self, cours):

        self.cours.ajouter_etudiant(self)

        self.cours.append(cours.titre)

    def afficher_infos(self):

        print(f"Nom : {self.nom}")

        print(f"Matricule : {self.matricule}")

        print("Cours inscrits :", self.cours)

class GestionEcole:

    def __init__(self, nom):

        self.nom = nom

        self.liste_etudiants = []

        self.liste_cours = []

    def ajouter_cours(self, cours):

        self.liste_cours.append(cours)

    def ajouter_etudiant(self, etu):

        self.liste_etudiants.append(etu)

    def inscrire_etudiant(self, matricule, titre_cours):

        etu = None

        for e in self.liste_etudiants:

            if e.matricule == matricule:

                etu = e

        if etu == None:

            print("Étudiant non trouvé")

        for c in self.liste_cours:

            if c.titre == titre_cours:

                cours = c

        etu.inscrire(cours)

    def afficher(self):

        print("École :", self.nom)

        print("Nombre d'étudiants :", len(self.liste_etudiants))

        for e in self.liste_etudiants:

            e.afficher_infos()

if __name__ == "__main__" : 

    ecole = GestionEcole("InnovaTech")

c1 = Cours("POO", 2)

c2 = Cours("SQL", 1)

ecole.ajouter_cours([c1, c2])

e1 = Etudiant("Sara", "A12")

e2 = Etudiant("Yassine", "A13")

ecole.ajouter_etudiant(e1)

ecole.ajouter_etudiant(e2)

ecole.inscrire_etudiant("A12", "POO")

ecole.inscrire_etudiant("A13", "SQL")

ecole.inscrire_etudiant("A13")

ecole.afficher()


