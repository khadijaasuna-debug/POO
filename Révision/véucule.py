class vehicule():
    def __init__(self,marque,modele,annee):
        self.marque=marque
        self.modele=modele
        self.__annee=annee
        self.véhicules=[]
    def get_annee(self):
        return self.__annee
    def set_annee(self,valeur):
        if valeur>1900:
            return self.__annee==valeur
    def ajouter_véhicule(self,vc):
        self.véhicules.append(vc)
    def afficher_infos(self):
        print("--------------------Véhicule--------------------")
        print("Marque : " ,self.marque)
        print("Modele : " ,self.modele)
        print("Annee : " ,self.get_annee())

class Voiture(vehicule):
    def __init__(self, marque, modele, annee,nb_portes):
        super().__init__(marque, modele, annee)
        self.nb_portes=nb_portes
    def afficher_infos(self):
        return super().afficher_infos(),print("Nombre des portes :",self.nb_portes)

class Moto(vehicule):
    def __init__(self, marque, modele, annee,cylindree):
        super().__init__(marque, modele, annee)
        self.cylindree=cylindree
    def afficher_infos(self):
        return super().afficher_infos(),print("Cylindree : ",self.cylindree)


Voiture1=Voiture("BMW","New",2020,4)
Voiture2=Voiture("MS","New",2025,2)
Moto1=Moto("BMW","New",2024,"yes")
Moto2=Moto("BENILI","New",2026,"yes")
vehicule1=vehicule("BMW","New",2020)
vehicule1.ajouter_véhicule(Voiture1)
vehicule1.ajouter_véhicule(Voiture2)
vehicule1.ajouter_véhicule(Moto2)
vehicule1.ajouter_véhicule(Moto1)
vehicule1.afficher_infos()