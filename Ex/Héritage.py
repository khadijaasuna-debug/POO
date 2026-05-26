class personne():
    def __init__(self , nom , email , adresse):
        self.nom=nom
        self.email=email
        self.adresse=adresse
    def __str__(self):
        return f"Nom : {self.nom} \nEmail : {self.email} \nAdresse : {self.adresse}"
class stagiaire(personne):
    def __init__(self, nom, email, adresse , filier):
        personne.__init__( self,nom, email, adresse)
        self.filier=filier
        
    def __str__(self):
        return super().__str__() +"\n" + " Filier : " + (self.filier)
class prof(personne):
    def __init__(self, nom, email, adresse , matricule):
        super().__init__( nom, email, adresse)
        self.matricule=matricule
    def __str__(self):
        return super().__str__()+"\n" + " Matricule : " + (self.matricule)
class Administration(personne):
    def __init__(self, nom, email, adresse , établissement , code):
        super().__init__( nom, email, adresse)
        self.établissement=établissement
        self.code=code
    def __str__(self):
        super().__str__() + " code : " + (self.code) + " établissement : " + (self.établissement )               
p1=personne("khadija" , "khadijamasrour61@gmail.com" , "sidimaarouf")
s1=stagiaire("khadija" , "khadijamasrour61@gmail.com" , "sidimaarouf" , "developpement degitale")
Pr=prof("khadija" , "khadijamasrour61@gmail.com" , "sidimaarouf" , "M102")
Ad=Administration("khadija" , "khadijamasrour61@gmail.com" , "sidimaarouf" , "Isfo",102)
print(Pr)