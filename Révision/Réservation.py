import re
class client():
    def __init__(self , nom , prénom,date_résérvation):
        self.nom=nom
        self.prénom=prénom
        self.date=date_résérvation
        self.services=["Coupe de cheveux","Entretien de la barbe","Rasage traditionnel","Services de relaxation et soins","Services supplémentaires"]
    def Notre_services(self):
        print("------------------------Notre services------------------------")
        for i in range(len(self.services)):
            print(f"   {i+1}-{self.services[i]}")
        print("--------------------------------------------------------------")


class Réservation():
    def __init__(self,):
        self.services=["Coupe de cheveux","Entretien de la barbe","Rasage traditionnel","Services de relaxation et soins","Services supplémentaires"]
        self.staffs=["younness","ayoube","mohammed","najib","reda","idriss"]


    def Notre_services(self):
        print("------------------------Notre services------------------------")
        for i in range(len(self.services)):
            print(f"   {i+1}-{self.services[i]}")
        print("--------------------------------------------------------------")


    def client(self):
        while True:
            Nom_complete=input("Entrez votre nom et prénom : ")
            Date_du_réservation=input("Entrez La date réservé sous form '../../....' : ")
            Nombre_service=int(input("Entrez le nombre de services pour vous : "))
            if Nombre_service<=len(self.services)+1:
                for i in range(Nombre_service):
                    service=input(f"Veuiellez entrez service numéro {i+1} : ")
            else:
                print("le nombre de notre services est 5 maximum")
            staff=input("Choisi un staff pour vous : ")
            Réponse=input("vous voullez Confirmer votre réservation écrire 'confirmer' si non 'repeté' :")
            if Réponse=="confirmer":
                Nom=r"[a-z]+.[a-z]+"
                Date=r"[0-9]{1,2}(/)[0-9]{1,2}(/)[0-9]{4}"
                if re.match(Nom,Nom_complete):
                    Nom_v="validée"
                else:
                    Nom_v="Non validée"
                if re.match(Date,Date_du_réservation):
                    Date_v="validée"
                else:
                    Date_v="Non validée"
                    
                if service in self.services:
                        service_v="validée"
                else:
                        service_v="Non validée"
                if staff in self.staffs:
                    staff_v="validée"
                else:
                    staff_v="Non validée"
                if Nom_v=="validée" and Date_v=="validée" and service_v=="validée" and staff_v=="validée":
                    print("Votre réservation est confirmer .")
                    break
                else:
                    print(f"Le nom est : {Nom_v}")
                    print(f"La Date est : {Date_v}")
                    print(f"Le service sélectionnée est : {service_v}")
                    print(f" staff sélectionnée est : {staff_v}")
                    print("Vous devez corriger les erreurs")
cl=Réservation()
cl.client()
