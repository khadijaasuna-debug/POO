class Salarie :
    compteur=0

    def __init__(self ,matricule , nom , prénom,salaire , tauxCS):
        self.__matricule=matricule
        self.nom=nom
        self.prénom=prénom
        self.salaire=salaire
        self.tauxCS=tauxCS
        Salarie.compteur+=1
    
    def __str__(self):
        return f"nom : {self.nom} \nprénom : {self.prénom} \nsalaire : {self.salaire} \ntauxCS : {self.tauxCS} \nmatricule : {self.__matricule} "

    def salairenet(self):
        SN=self.salaire-(self.salaire*self.tauxCS/100)
        print("totale : " , SN)
        return SN
    
    def get_matricule(self):
        return self.__matricule
    
    def comparer(self,objet2):
        if self.salaire > objet2.salaire :
            print(self.nom," est celui qui a le salaire le plus élevé.")
        else:
            print(objet2.nom,"est celui qui a le salaire le plus élevé.")

    def comparer_salairnet(self,objet2,):
        S1=self.salairenet()
        S2=objet2.salairenet()
        if S1 > S2 :
            print(self.nom,"est celui qui a le salaire net le plus élevé.")
        else:
            print(objet2.nom,"est celui qui a le salaire net le plus élevé.")

    def affiche_compteur(self):
        print(self.compteur)

    @classmethod
    def aff_cpt(cls):
        print(cls.compteur)

class Manager(Salarie):
    def __init__(self, matricule, nom, prénom, salaire, tauxCS):
        super().__init__(matricule, nom, prénom, salaire, tauxCS)
        self.equipe=[]
    def __str__(self):
        return super().__str__() + f"\nEquipe : {self.equipe} "  
    def ajout_salarie(self,objet):
        obj=[]
        obj.append(objet.nom)
        obj.append(objet.prénom)
        obj.append(objet.salaire)
        self.equipe.append(obj)   
        print(self.equipe) 
print("-------------------Salarie-------------------")
Salarie1=Salarie("mp","masrour","prénom",200000,20)
print(Salarie1)
Salarie1.salairenet()
Salarie2=Salarie("1M","melan","maryame",2000,23)
Salarie1.comparer(Salarie2)
Salarie1.comparer_salairnet(Salarie2)
Salarie.aff_cpt()
Salarie1.affiche_compteur()
print("-------------------Manager-------------------")
Manager1=Manager("1M","masrour","khadija",2000,23)
print(Manager1)
Manager1.ajout_salarie(Salarie1)
Manager1.ajout_salarie(Salarie2)
print(Manager1)
