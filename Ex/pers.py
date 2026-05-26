from tp1 import perssone
contour=0
class perssone():

    def __init__(self,matricule,nom,prénom , anné_naissance):
        contour+=1
        self.matricule=matricule
        self.nom=nom
        self.prénom=prénom
        self.anné_naissance=anné_naissance
    def __str__(self):
        return  f"marticule :  {self.matricule} \n Nom :   {self.nom} \n Prénom :   {self.prénom}  \n Anné du naissance :   {self.anné_naissance}"
    def comparer_matricule(self,objet2):
        if self.matricule == objet2.matricule :
            print(f"{self.prénom} et {objet2.prénom} sont le meme matricule .")
    def calculer_age(self,annee_courante):
        return annee_courante-self.anné_naissance
         
    def comparer_age(self,objet2):
        if self.calculer_age(2026) == objet2.calculer_age(2026) :
            print(f"{self.prénom} et {objet2.prénom} sont le meme age .")

perssone1=perssone("M10" , "Masrour" , "khadija " , 2008)
perssone2=perssone("M10" ,"Masrour" ,  "khadija " , 2008)
perssone3=perssone("M09" ,"ZAGUY" ,  "Maroua " , 2007)
print(perssone1)
perssone1.comparer_matricule(perssone2)
perssone1.comparer_matricule(perssone3)
perssone1.comparer_age(perssone2)
perssone1.comparer_age(perssone3)
print("contour : " , perssone.contour)