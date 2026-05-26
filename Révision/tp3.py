class voiture():
    def __init__(self,marque,couleur,vitesse):
        self.marque=marque
        self.couleur=couleur
        self.vitesse=vitesse
    def affiche_info(self):
        print(f"------------ AFFICHE INFOS ------------")
        print(f"--marque-- : {self.marque} \n--vitesse-- : {self.vitesse} \n--couleur-- : {self.couleur}")
    def accelerer(self):
        return self.vitesse + 10
    def freiner(self):
        return self.vitesse - 5
    def afficherVitesse(self):
        print(f"la vitesse du voiture : {self.vitesse}")
BMW_M4 = voiture("BMW","Noir",80)
BMW_M4.affiche_info()
BMW_M4.accelerer()
BMW_M4.freiner()
BMW_M4.afficherVitesse()