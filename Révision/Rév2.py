import re

class Client :
    def __init__(self,nom,email,telephone):
        self.__nom = nom
        self.__email = email
        self.__telephone = telephone
    def get_nom(self):
        return self.__nom
    def get_email(self):
        return self.__email 
    def get_telephone(self):
        return self.__telephone
    name = property(get_nom)
    Email = property(get_email)
    phone = property(get_telephone)
    def __str__(self):
        return (
        f"Name : {self.__nom} \n"
        f"Email: {self.__email} \n"
        f"Phone: {self.__telephone}"
        )
    def verification(self):
        exp_reg1 =r"[a-z A-Z]{,30}$"
        exp_reg2 =r"[a-z]+[0-9]*.(@gmail\.com|@outlook\.ma)"
        exp_reg3 =r"(06|07)[0-9]{8}"
        while True:
            name = input("votre nom :")
            if re.match(exp_reg1,name):
                print("le nom est validée")
                break 
            else:
                print("le nom est invalide veuillez entrer votre nom respectons la form suivant : [lettres]")
                
        while True:
            email = input("votre email :")
            if re.match(exp_reg2,email):
                print("l'email est validée")
                break
            else:
                print("l'Email est invalide veuillez entrer votre Email respectons la form suivant : [lettres] [chiffres] [gmail.com ou ofppt.com]")
        while True:
            tele = input("votre numero : ")
            if re.match(exp_reg3,tele):
                print("le téléphone est validée")
                break
            else:
                print("le téléphone est invalide veuillez entrer votre téléphone respectons la form suivant : [06 ou 07] [chiffres {8}]")
class CompteBancaire :
    nb_comptes=0
    def __init__(self,numero,client,solde):
        self._numero = numero
        self._client = client
        self._solde = solde
        CompteBancaire.nb_comptes+=1
    def deposer(self,montant):
        self._solde+=montant
        print("montant actuelle :",self._solde)
Nom = input("donnez votre nom : ") 
Email = input("donnez votre email : ")
Telephonne = input("donnez votre numero de telephone : ") 
C1 = Client( Nom,Email,Telephonne)
Client1 = CompteBancaire( Nom,Email,Telephonne)
CMP=CompteBancaire(32,"nouh",20000)
CMP.deposer(2000)
C1.verification()
print(C1)