nb_comptes=0
class Comptbancaire:
    def __init__(self,num,client,sold):
        self._numéro=num
        self._client=client
        self._solde=sold
        

    def deposer_montant(self,montant_ajouté):
        self._solde+=montant_ajouté
        print("solde du compte : " ,self._solde)

compte1=Comptbancaire(180,"Khadija",200000000)
compte1.deposer_montant(10000)