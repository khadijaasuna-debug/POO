class Livre():
    def __init__(self,titre,auteur,nb_pages):
        self.titre=titre
        self.auteur=auteur
        self.nb_pages=nb_pages
    def est_long(self):
        if self.nb_pages>=200:
            return True
    def afficher(self):
        print("----------------------------Infos----------------------------")
        print("Titre : ",self.titre)
        print("Auteur : ",self.auteur)
        print("Nombre des pages : ",self.nb_pages)

class Roman(Livre):
    def __init__(self,titre,auteur,nb_pages,genre):
        super().__init__(titre,auteur,nb_pages)
        self.genre=genre
    def afficher(self):
        return super().afficher(),print("Genre : ",self.genre)
    
class Manuel(Livre):
    def __init__(self, titre, auteur, nb_pages,matiere):
        super().__init__(titre, auteur, nb_pages)
        self.matiere=matiere
    def afficher(self):
        return super().afficher(),print("Matiere : ",self.matiere)
    
Can_heart_me=Roman("Can't Heart me","Daved",200,"Infographique")
El_fostouk=Roman("El foutsok","X",250,"Info")

Mathématique=Manuel("Mathématique Manuel","aut",260,"Math")
Fi_Ri7ab=Manuel("Fi ri7ab altarbiya el islamiya","aut",260,"Education islamic")
Can_heart_me.afficher()
El_fostouk.afficher()
Mathématique.afficher()
Fi_Ri7ab.afficher()