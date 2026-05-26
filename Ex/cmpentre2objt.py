class stagaire():
    def __init__(self , code , filier,age,note:list):
        self.code=code
        self.age=age
        self.filier=filier
        self.note=note
    #Equals : 
    def __eq__(self, objt2):
        if self.filier==objt2.filier:
            return True
        else : return False

    #less than : iférieur à
    def __lt__(self, objt2):
        if self.age < objt2.age:
            return True
        else : return False
    
    
    def moyenne(self):
        somme=0
        for i in range(len(self.note)):
            somme+=self.note[i]
        moyenne=somme/len(self.note)
        print("moyenne : " ,moyenne)
        return 
        

s1=stagaire("M102","DD" ,16,[18.5,18.5,19])
s2=stagaire("M103","ID" , 17,[18.5,17.5,19.2])
print(s1==s2) # appelé la méthode __eq__
print(s1<s2) # appelé la méthode __lt__
#print(s1+s2) # appelé la méthode __add__
s1.moyenne()
s2.moyenne()