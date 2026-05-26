class étudiant():
    def __init__(self , num , Nom , age):
        self.Note=[]
        self.numero=num
        self.nom=Nom
        self.Age=age
    def affiche_info(self):
        print(f"Nom \v : \v {self.nom}")
        print(f"Numéro \v : \v {self.numero}")
        print(f"Age \v : \v {self.Age} ans")
    def ajouter_notes(self,note):
        self.Note.append(note)
    def moyenne(self,nombre):
        moyenne=sum(self.Note)/nombre
        return moyenne
    def validation(self ):
        if self.moyenne >= 10:
            print("validé")
        else :
            print("non validé")
        return
étudiant1=étudiant(25,"khadija",17)
étudiant1.affiche_info()
Nombres_notes=int(input("saisir le nombres de notes : "))
for i in range(Nombres_notes):
    note=int(input("ajouter note : "))
    étudiant1.ajouter_notes(note)
étudiant1.validation(Nombres_notes)