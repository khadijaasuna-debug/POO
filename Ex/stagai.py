
from tp1 import perssone
class stagiaire(perssone):
    def __init__(self, matricule, nom, prénom, anné_naissance , cin , niv , filier , nb_heures_absence):
        super().__init__(matricule, nom, prénom, anné_naissance)
        self.cin=cin
        self.niveau=niv
        self.filier=filier
        self.nb_h_ab=nb_heures_absence
    def __str__(self):
        return super().__str__() + f"\n cin :  {self.cin} \n Niveau : {self.niveau} \n Filier :  {self.filier} \n  Nombre d'heures d'absence :  {self.nb_h_ab}"
