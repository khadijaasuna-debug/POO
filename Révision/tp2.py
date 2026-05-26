class personne():
    def __init__(self,nom,age):
        self.nom=nom
        self.age=age
    def affichage(self):
        print(f"je suis {self.nom} , j'ai {self.age} ans .")
me=personne("khadija",18)
me.affichage()