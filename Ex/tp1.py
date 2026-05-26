
class perssone():
    compteur=0
    def __init__(self,matricule,nom,prénom , anné_naissance ):
        self.__matricule=matricule
        self.__nom=nom
        self.prénom=prénom
        self.anné_naissance=anné_naissance
        perssone.compteur+=1
    def set_marticule(self,mat):
        if type(mat)==str:
            self.__marticule=mat
            return self.__marticule
        else:
            print(" matricule not defind ")
    def __str__(self):
        return  f"marticule :  {self.set_marticule("gl")}\n Prénom :   {self.prénom}  \n Anné du naissance :   {self.anné_naissance}"
    def get_nom(self):
        return f"Nom :   {self.__nom} "
    cole=property(get_nom,set_marticule)
    def comparer_matricule(self,objet2):
        if self.__matricule == objet2.__matricule :
            print(f"{self.prénom} et {objet2.prénom} sont le meme matricule .")
    def calculer_age(self,annee_courante):
        return annee_courante-self.anné_naissance
    def __del__(self):
        print("l'objet est supprimée . ") 
        perssone.compteur-=1   
    def comparer_age(self,objet2):
        if self.calculer_age(2026) == objet2.calculer_age(2026) :
            print(f"{self.prénom} et {objet2.prénom} sont le meme age .")
class stagiaire(perssone):
    niv="2A"
    
    def __init__(self, matricule, nom, prénom, anné_naissance , cin ,  filier , nb_heures_absence):
        super().__init__(matricule, nom, prénom, anné_naissance)
        self.cin=cin
        self.filier=filier
        self.nb_h_ab=nb_heures_absence
       
    
    def __str__(self):
        return super().__str__() + f"\n cin :  {self.cin} \n Filier :  {self.filier} \n  Nombre d'heures d'absence :  {self.nb_h_ab}"

class employe(perssone):
    
    def __init__(self, matricule, nom, prénom, anné_naissance ,annee_embauche , salaire , heure_supplementaire):
        super().__init__(matricule, nom, prénom, anné_naissance)
        self.an_em=annee_embauche
        self.salaire=salaire
        self.h_sup=heure_supplementaire
        
    def __str__(self):
        return super().__str__()+ f"\n annee embauche:  {self.an_em} \n salaire : {self.salaire} \n heure supplementaire :  {self.h_sup} "
    def calcule_salaire_totale(self,h_rem):
        salaire_totale=self.salaire+(h_rem*self.h_sup)
        return salaire_totale
if __name__ == "__main__" :
    print("------------------Personne------------------")
    perssone1=perssone("M10" , "Masrour" , "khadija " , 2008)
    perssone2=perssone("M10" ,"Masrour" ,  "khadija " , 2008)
    perssone3=perssone("M09" ,"ZAGUY" ,  "Maroua " , 2007)
    print(perssone1.get_nom())
    print(perssone1.set_marticule("gh"))
    print(perssone1)
    perssone1.comparer_matricule(perssone2)
    perssone1.comparer_matricule(perssone3)
    perssone1.comparer_age(perssone2)
    perssone1.comparer_age(perssone3)
    print(perssone1.cole)
    perssone1.cole="klm"
    print(perssone.compteur)

    print("------------------stagiare------------------")
    stagiaire1=stagiaire("M10" , "Masrour" , "khadija " , 2008,"BW7890", "developpement degitale" , 1)
    stagiaire2=stagiaire("M10" , "Masrour" , "khadija " , 2008,"BW7890",  "developpement degitale" , 1)
    print(stagiaire1)
    print("NIveau : ",stagiaire1.niv)
    print(stagiaire.compteur)
    del stagiaire2

    print("------------------Employe------------------")
    employe1=employe("M09" , "Masrour" , "khadija " , 2008,5, 15000.5  , 5)
    print(employe1)
    employe1.calcule_salaire_totale(400)
    print(employe.compteur)
    print("------------------------------------")
