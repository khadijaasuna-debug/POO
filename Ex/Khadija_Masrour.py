
print("--~List~--")

# 1)- List 
langages = ["Python", "Java", "C++", "JavaScript", "C"] 
langages.append("GO") # ajouter la langage "GO"
langages[-1]="PHP" # modifier le dernier élèments ("GO")
del langages[-1] # supprimer le dernier élèment la langage "PHP" 

print(langages) # affichage du liste "Nom"

# alors la liste est une collection capable du modiffication 



print("--~Tuple~--")


# 2)- TUPLE
stagiaire=["Khadija",17 , "Casablanca"]
print("Nom : " , stagiaire[0])  # affichage du "Khadija"
print("age : " , stagiaire[1]) # affichage du l'age
print("Ville : " , stagiaire[-1]) # affichage du ville

# alors Tuple est une collection non modifiable




print("--~dictionnaire~--")

# 3)- dictionnaire

etudiants ={"nom": "khadija","age": 22, "notes": [17, 17.5, 18]}

somme= sum(etudiants["notes"])
Moyenne=somme/3
print("Nom d'étudiant : ",etudiants["nom"])
print("Age d'étudiant : ",etudiants["age"])
print(etudiants)
print("Moyenne : " , Moyenne)

# Un dictionnaire stocke des données sous forme de paires clé → valeur. 




print("--~List & dictionnaire~--")


# 4)- list-dectionnaire

etudiants = [
    {"nom": "Maroua", "notes": [17.5, 18.5, 19]},
    {"nom": "Samia", "notes": [19, 18, 17.5]},
    {"nom": "Wassila", "notes": [18, 17.5, 18]}
]
# pour Maroua
Sum_maroua=sum(etudiants[0]["notes"])
Moy_maroua=Sum_maroua/3
# pour Samia
Sum_samia=sum(etudiants[1]["notes"])
Moy_saima=Sum_samia/3
# pour wassila
Sum_wssila=sum(etudiants[-1]["notes"])
Moy_wassila=Sum_wssila/3

#Affichage

# Maroua
print("Nom : " , etudiants[0]["nom"])
print("Moyenne : " , Moy_maroua)

# Samia
print("Nom : " , etudiants[1]["nom"])
print("Moyenne : " , Moy_saima)

# Wassila
print("Nom : " , etudiants[-1]["nom"])
print("Moyenne : " , Moy_wassila)

# avec bouclle
print("---avec boucle ---")

for i in range(len(etudiants)):
    Sum=sum(etudiants[i]["notes"])
    Moy=Sum/3

    print("Nom : " , etudiants[i]["nom"])
    print("Moyenne : " , Moy)

    