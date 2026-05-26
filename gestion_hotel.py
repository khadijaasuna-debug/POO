class chambre():
    def __init__(self,num,type,prix_nuit):
        self.num=num
        self.type=type
        self.prix_nuit=prix_nuit
        self.disponible="True"
    def reserver(self):
        self.disponible="est non disponible"
    def libérer(self):
        self.disponible="est disponible"
    def afficher_infos(self):
        print("--------------------chambre infos--------------------")
        print("le numéro du chambre : ",self.num)
        print("le type du chambre: ",self.type)
        print("le prix du chambre par nuit: ",self.prix_nuit)
        print("la chambre : ",self.disponible)

class chambre_vip(chambre):
    def __init__(self, num, type, prix_nuit,service_speciale):
        super().__init__(num, type, prix_nuit)
        self.service_speciale=service_speciale
    def afficher_infos(self):
        return super().afficher_infos(),print("les service spéciale du chambre vip :",self.service_speciale)
    
class Hotel():
    def __init__(self):
        self.chambres=[]
    def ajouter_chambre(self,chambre):
        self.chambres.append(chambre)
    def supprimer_chambre(self,numero):
        for i in range(len(self.chambres)):
            if numero==self.chambres[i].num:
                self.chambres.pop[i]
    def chercher_chambre(self,numero):
        for i in range(len(self.chambres)):
            if numero==self.chambres[i].num:
                print(self.chambres[i].afficher_infos())

chambre1=chambre(1,"double",250)
chambre2=chambre(2,"double",250)
chambre3=chambre(3,"simple",200)
chambre4=chambre(4,"double",250)
chambre1.libérer()

Hotel1=Hotel()
Hotel1.ajouter_chambre(chambre1)
Hotel1.ajouter_chambre(chambre2)
Hotel1.ajouter_chambre(chambre3)
Hotel1.ajouter_chambre(chambre4)

Hotel1.chercher_chambre(1)
Hotel1.chercher_chambre(3)
