class Stagaire :
    # Constructeur pat défaut
    def __init__(self):
        self.code = 0
        self.fillier = ""
        self.niveau = None
#Creation d'objet
Stagaire1 = Stagaire()
Stagaire1.code = 102
Stagaire1.fillier = "DD"
Stagaire1.niveau = "1A"
print(Stagaire1.code , Stagaire1.fillier , Stagaire1.niveau)

class stagaire :
    # Constructeur paramétré
    def __init__(self , id , fil , niv ):
        self.code = id
        self.fillier = fil
        self.niveau = niv
#Creation d'objet
stagaire1 = stagaire(102 , "DD" , "1A")
print(stagaire1.code , stagaire1.fillier , stagaire1.niveau)

class stagaire :
    # Constructeur paramétré
    def __init__(self , id , fil , niv , n1 , n2 ):
        self.code = id
        self.fillier = fil
        self.niveau = niv
        self.note1 = n1 
        self.note2=n2
    def moyenne(self):
        global moy
        somme= self.note1 + self.note2
        moy= somme/2
        return moy
    def mention(self):
        
        if moy>=10 and moy<=12:
            mention="Passable"
        elif moy>=12 and moy<=14:
            mention="Assez-Bien"
        elif moy>=14 and moy<=16:
            mention="Bien"
        elif moy>=16 and moy<=20:
            mention="très Bien"
        elif moy<10:
            mention="éliminé"
        else :
            mention="Error"
        return mention
        
    def affiche_infos(self):
        print("code : " , self.code , "Fillier : " , self.fillier ,"Niveau : " , self.niveau ,)
    def affiche_moyenne_mention(self):
        print("Moyenne : ",self.moyenne(),"et de mention : " , self.mention())
#Creation d'objet
stagaire1 = stagaire(102 , "DD" , "1A" , 16 , 17)
stagaire1.affiche_infos()
stagaire1.affiche_moyenne_mention()