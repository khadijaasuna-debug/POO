import tp1
print(__name__)
from pers import perssone
from stagai import stagiaire
from empl import employe
print("------------------Personne------------------")
perssone1=perssone("M10" , "Masrour" , "khadija " , 2008)
perssone2=perssone("M10" ,"Masrour" ,  "khadija " , 2008)
perssone3=perssone("M09" ,"ZAGUY" ,  "Maroua " , 2007)
print(perssone1)
perssone1.comparer_matricule(perssone2)
perssone1.comparer_matricule(perssone3)
perssone1.comparer_age(perssone2)
perssone1.comparer_age(perssone3)

print("------------------stagiare------------------")
stagiaire1=stagiaire("M10" , "Masrour" , "khadija " , 2008,"BW7890", "1er anne" , "developpement degitale" , 1)
print(stagiaire1)

print("------------------Employe------------------")
employe1=employe("M09" , "Masrour" , "khadija " , 2008,5, 15000.5  , 5)
print(employe1)
employe1.calcule_salaire_totale(400)