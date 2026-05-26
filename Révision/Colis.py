class Colis():
    ctn=0
    def __init__(self,numero,expediteur,destinataire,poids):
        self.numero=numero
        self.exp=expediteur
        self.dest=destinataire
        self.poids=poids
        Colis.ctn+=0
        self.statuts=["crée"]
    def ajouter_statut(self,statut):
        self.statuts.append(statut)
        print("statut accteuil est : " , statut)
    def dernier_statut(self):
        return self.statuts[-1]
    def affiche_info(self):
        print("Numero : " , self.numero)
        print("Expediteur : " , self.exp)
        print("Destinataire : " , self.dest)
        print("Poids: " , self.poids)
        print("le dernier statut est : " , self.dernier_statut())


class ColisExpress(Colis):
    def __init__(self, numero, expediteur, destinataire, poids):
        super().__init__(numero, expediteur, destinataire, poids)
        self.livraison=" "
        while True:
            bool=input("Tu veux livraison rapide choisi 'True' Sinon 'False' : ")
            if bool=="True":
                self.livraison="Livraison rapide"
                break
            elif bool=="False":
                self.livraison="Livraison lent"
                break
            else:
                print("True/False")

    def affiche_info(self):
        super().affiche_info(), print(self.livraison)


class ColisFragile(Colis):
    def  __init__(self, numero, expediteur, destinataire, poids,niv_fragilite):
        super().__init__(numero, expediteur, destinataire, poids)
        self.niveau_fragilite=niv_fragilite
    def affiche_info(self):
         super().affiche_info() , print("Niveau du fragilite : " , self.niveau_fragilite)


class AgenceLivriason():
    def __init__(self):
        self.colis=[]
    def ajouter_colis(self,Colis):
        self.colis.append(Colis)
    

    def recherch_colis(self,numero):
        var=""
        for i in range (len(self.colis)):
            if numero == self.colis[i].numero:
                print("ce numéro est trouvé")
                var="tr"
                break
        if  var!="tr":
            print("ce numero est introuvable")
        

    def supprimer_colis(self,numero):
        for i in range (len(self.colis)):
            if numero == self.colis[i].numero:
                self.colis.pop(i)
                break
    def afficher_colis(self):
        for i in range (len(self.colis)):
            print(f"Colis N° {i+1}: Numéro du colis: {self.colis[i].numero} , expediteur: {self.colis[i].exp} , Destinataire: {self.colis[i].dest} , Poids :{self.colis[i].poids} , Statuts :{self.colis[i].statuts} .")

    def poid_Totale(self):
        Totale=0
        for i in range (len(self.colis)):
            Totale+=self.colis[i].poids
        print("Le poids totale: ",Totale)
            
              

    



print("---------------------------------------------Colis---------------------------------------------")
Colis1=Colis(1,"Khadija","Samia",15)
Colis2=Colis(2,"Maroua","Wassila",5)
Colis3=Colis(3,"Samia","Maroua",1)
Colis4=Colis(4,"Wassila","Khadija",10)
Colis1.ajouter_statut("Crée")
Colis1.ajouter_statut("en cours")
Colis1.ajouter_statut("Complete")
Colis1.affiche_info()

print("---------------------------------------------Colis Expresse---------------------------------------------")
Colisexp=ColisExpress(2,"lol","lm",15)
Colisexp.affiche_info()

print("---------------------------------------------Colis Fragilité---------------------------------------------")
ColisFragile1=ColisFragile(1,"Khadija","Samia",15,2)
ColisFragile1.affiche_info()

print("---------------------------------------------Agence du Livraison---------------------------------------------")
agence1=AgenceLivriason()
agence1.ajouter_colis(Colis1)
agence1.ajouter_colis(Colis2)
agence1.ajouter_colis(Colis3)
agence1.ajouter_colis(Colis4)
agence1.supprimer_colis(3)
agence1.afficher_colis()
agence1.recherch_colis(7)
agence1.poid_Totale()