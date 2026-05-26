import re
class client():
    def __init__(self):
        self.__nom=None
        self.__email=" "
        self.__telephone=" "

    def er_nom(self):
        while True:
            nom=input("entrez votre nom : ")
            self.__nom=nom
            exp_re=r"[a-z]{,30}$"
            if re.match(exp_re,self.__nom):
                break
            
    
    def er_email(self):
        email=self.__email
        exp_re=r"[a-z]+[0-9]*@(gmail\.com|outlook\.ma)"
        if re.match(exp_re,email):
            email= self.__email
        else: 
            return f"le email est non validée "
        
    def er_telephone(self):
        telephone=self.__telephone
        exp_re=r"(06|07)[0-9]{8}"
        if re.match(exp_re,telephone):
            telephone= self.__telephone
        else: 
            return f"le telephone est non validée "
        
    def get_nom(self):
        return self.er_nom()
    
    def get_email(self):
        return self.er_email()
    
    def get_telephone(self):
        return self.er_telephone()
        
    
    Email=property(get_email)
    Telephone=property(get_telephone)
    
    def __str__(self):
        return f"Nom : {self.__nom} \nEmail : {self.Email} \nTelephone : {self.Telephone}"
class comptebancaire:
    nb_comptes=0
    def __init__(self,numero,client,solde):
        self._numero=numero
        self._client=client
        self._solde=solde
        comptebancaire.nb_comptes+=1
    def deposer(self,montant):
        self._solde+=montant
        print("votre solde : ",self._solde)




c1=client()
print(c1)

compte=comptebancaire(56,"khadija",2000000)
compte.deposer(999999)