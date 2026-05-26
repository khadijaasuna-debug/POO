class personne():
    def __init__(self,nom,prenom,age):
        self.nom=nom
        self.prenom=prenom
        self.age=age
    def est_majeur(self):
        if self.age>=18:
            return True
    def afficher_infos(self):
        print("-----------------Infos-----------------")
        print("Nom : ",self.nom)
        print("Prenom : ",self.prenom)
        print("Age : ",self.age)

class Employe(personne):
    def __init__(self,nom,prenom,age,salaire):
        super().__init__(nom,prenom,age)
        self.__salaire=salaire
    def get_salaire(self):
        return self.__salaire
    def set_salaire(self,valeur):
        if valeur>=0:
            return self.__salaire==valeur
    def afficher_infos(self):
        return super().afficher_infos(),print("Salaire : ",self.get_salaire())
    
class compteBancaire():
    def __init__(self,numero,titulaire,solde):
        self.numero=numero
        self.titulaire=titulaire
        self.solde=solde
    def deposer(self,montant):
        self.solde+=montant
    def retirer(self,montant):
        if montant<=self.solde:
            self.solde-=montant
    def afficher(self):
        print("Numéro du compte : ",self.numero)
        print("Titulaire : ",self.titulaire)
        print("Solde du compte : ",self.solde)

