from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome:str=""):
        self.nome = nome
    
    @abstractmethod
    def emitir_som(self):
        print(f'{self.nome} e {self.__class__.__name__} e esta emitindo um som! ')

class Pato(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: 'QUA! QUA! QUA!'")

class Cachorro(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: 'AU! AU! AU!'")
    
class Spitz(Cachorro):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer: au! au! au!')

class PitBull(Cachorro):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer: RUHF! RUHF! RUHF')
    
class Gato(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer: "MIAU! MIAU! MIAU"')
    
class Galinha(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: 'PAH! PAH! PAH'")
    
    