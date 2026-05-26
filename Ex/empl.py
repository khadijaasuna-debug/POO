
from tp1 import perssone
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