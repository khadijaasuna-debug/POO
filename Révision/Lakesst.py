class produit():
    def __init__(self,Nom_produit,Prix_produit,qantité_produit):
        self.Nom_produit=Nom_produit
        self.Prix_produit=Prix_produit
        self.qantité_produit=qantité_produit
    

class Kesste(produit):
    def __init__(self, Nom_produit, Prix_produit, qantité_produit,agence,code,Date):
        super().__init__(Nom_produit, Prix_produit, qantité_produit)
        self.produits=[]
        self.Totale=0  
        self.Agence_nom=agence
        self.Agence_code=code
        self.date=Date


    def ajouter(self,objt):
        self.produits.append(objt)
    def addition(self):
        for i in range(len(self.produits)):
            self.Totale+=self.produits[i].Prix_produit*self.produits[i].qantité_produit
    def affichage(self):
        print("---------------------------------------------------")
        print("  Nom d'agence : " , self.Agence_nom)
        print("  La Date: " , self.date)
        print("  Numéro d'agence: " , self.Agence_code)
        print("                        \n")
        print("  Les produits achetés avec leur prix  ")
        print("  _____________________________________________")
        print("  | Nom du produit | Prix | Qantité du produit |")
        print("  |________________|______|____________________|")
        for i in range(len(self.produits)):
            print(f"  | {self.produits[i].Nom_produit}           |{self.produits[i].Prix_produit}DH's|  {self.produits[i].qantité_produit}                 |")
            print("  |________________|______|____________________|")
        print("                        ")
        print("  Totale : " , self.Totale,"DH's")
        print("  Merci pour votre confiance " )
        print("---------------------------------------------------")
p1=produit("Bimo",15,2)
p2=produit("Momo",45,1)
kest=Kesste("Bimo",15,3,"Bim","M1097","Le 01/02/2026")
kest.ajouter(p1)
kest.ajouter(p2)
kest.addition()
kest.affichage()