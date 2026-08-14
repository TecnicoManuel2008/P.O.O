'''
class Personne:
    pass
    
    
personne1 = Personne()

personne1.nom = 'Rosa'
personne1.age = 37
personne1.poids = 8.99

print(per '''

"""
setattr(objecto, attribute, valer)
delattr(objct, attribute)

"""

class User:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age
        
    def bienvenue(self):
        print(f"User: {self.nom}, age: {self.nom}")
        

personne = User(nom='Pierre B. puckin', age=22)

setattr(personne, "nom", "teresa")
delattr(personne, "age")
#setattr(personne, "age", 