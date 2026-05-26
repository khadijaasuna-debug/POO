class compte_bancair():
    def __init__(self ,montant_i=None, num_compt=None , Nom="khadija"):
        self.montant_initial=montant_i
        self.numero_compt=num_compt
        self.nom=Nom
    def affiche_info(self):
        print( "Le montant initial : " , self.montant_initial , "\n" , "Le numéro du compt : " , self.numero_compt , "\n" , " Nom : " , self.nom )

    def  Ajouter_montant(self,montant):
        mon=self.montant_initial + montant
        print(f"le montant {montant} est ajouté voilà votre montant totale est : {mon}")
        return mon
    def Retirer_montant( self, montant):
        ret=self.montant_initial-montant
        print(f"retire du {montant} est réussite voilà la montant totale qui rest dans votre compte est : {ret}")
        return ret
    def comparer_salair(self,objet2):
        if self.montant_initial > objet2.montant_initial :
            print(f"{self.nom} est celui qui a le salaire le plus élevé .")
        elif self.montant_initial < objet2.montant_initial :
            print(f"{objet2.nom} est celui qui a le salaire le plus élevé .")
        else:
            print(f"les deux montans sont égaux .")
        return
    def Virement(self,objet2,montant) :
        if montant <= self.montant_initial :
            objet2.montant_initial +=montant
            self.montant_initial-=montant
            print(f"la transformastion du montant est réussi alors totale du compt {objet2.nom} est : {objet2.montant_initial}")
            print(f"la transformastion du montant est réussi alors totale du compt {self.nom} est : {self.montant_initial}")
        else :
            print("erreur")
        return
    def __str__(self):
        return f" matricule : {self.montant_initial}" f" numéro du compt : {self.numero_compt}" f" Nom : {self.nom}"
client=compte_bancair(20000,"N102" , "khadija")
client.affiche_info()
client.Ajouter_montant(200)
client.Retirer_montant(100)
client2=compte_bancair(2000,"B109","malin")
client.comparer_salair(client2)
client.Virement(client2,200000)
print("\n",client)
print("\n",client2)




