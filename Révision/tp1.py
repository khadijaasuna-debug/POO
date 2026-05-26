class stagiaire():
    def __init__(self,nom,prénom,note):
        self.nom=nom
        self.prénom=prénom
        self.note=note
    def affichage(self):
        print(f"Nom : {self.nom} \n Prénom : {self.prénom} \n Note : {self.note} ")
#-----------Objet stagiaire------------
stagiaire1=stagiaire("masrour","khadija",18)
stagiaire1.affichage()