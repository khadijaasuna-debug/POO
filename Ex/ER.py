import re

Emaill="etudiant@gmail.com"
email=r"[a-z]+[0-9]*.@(gmail\.com|ofppt\.ma)"
if re.match(email , Emaill):
    print("email est validéé")
else:
    print("email non validéé")


Phon1 = "+212612345678"
EXP=r"(\+212)[0-9]{9}"
if re.match(EXP , Phon1): 
    print("phone est validéé")
else:
    print("phone non validéé")



Websit="https://ofppt.ma"
EXP1=r"(https://)[a-z]+(\.ma|\.com)"
if re.match(EXP1 , Websit):
    print("website est validéé")
else:
    print("website non validéé")
Cod ="M103-POO"
EXP2=r"(M10)[0-9](-)[a-zA-Z]+"
if re.match(EXP2 , Cod):
    print("code est validéé")
else:
    print("code non validéé")