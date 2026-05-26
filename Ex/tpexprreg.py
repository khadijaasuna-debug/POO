import re
class client():
    def __init__(self,nom,email,telephone):
        self.__nom=nom
        self.__email=email
        self.__telephone=telephone

    def er_nom(self):
        nom=self.__nom
        exp_re=r"[a-z]{,30}$"
        if re.match(exp_re,nom):
            return self.__nom
        else: 
            return f"le nom est non validée " 
    
    def er_email(self):
        email=self.__email
        exp_re=r"[a-z]+[0-9]*@(gmail\.com|outlook\.ma)"
        if re.match(exp_re,email):
            return self.__email
        else: 
            return f"le email est non validée "
        
    def er_telephone(self):
        telephone=self.__telephone
        exp_re=r"(06|07)[0-9]{8}"
        if re.match(exp_re,telephone):
            return self.__telephone
        else: 
            return f"le telephone est non validée "
        
    def get_nom(self):
        return self.er_nom()
    
    def get_email(self):
        return self.er_email()
    
    def get_telephone(self):
        return self.er_telephone()
        
    Nom=property(get_nom)
    Email=property(get_email)
    Telephone=property(get_telephone)
    
    def __str__(self):
        return f"Nom : {self.Nom} \nEmail : {self.Email} \nTelephone : {self.Telephone}"



Nom=input("entrez votre nom : ")
Email=input("entrez votre Email : ")
Téléphone=input("entrez votre Téléphone : ")
c1=client(Nom,Email,Téléphone)
print(c1)

    