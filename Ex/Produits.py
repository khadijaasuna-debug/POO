class produit():
    def __init__(self,nom,code):
        self.__nom=nom
        self.__code=code
    def get_nom(self):
        return self.__nom
    def get_code(self):
        return self.__code
    Nom=property(get_nom,)
    Code=property(get_code,)
class compotition(produit):
    def __init__(self,produit,quantité):
        self.produit=produit
        self.__quantité=quantité
    def get_produit(self):
        return f"Nom : {self.Nom} \nCode : {self.Code}"
    def set_produit(self,nom,code):
        return  self.Nom==nom , self.Code==code
p1=produit("gel","M10")
print(p1.Code)
print(p1.Nom)
c1=compotition(p1,45)
print(c1.get_produit)