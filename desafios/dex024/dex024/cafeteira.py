from abc import ABC, abstractmethod

class BebidaQuente(ABC):
    
    def preparar(self):
        print("---- Iniciando o Prepado ----")
        self.ferver_agua()
        self.misturar()
        self.servir()
        print("---- Bebida Pronta ----")
        
    def ferver_agua(self):
        print("1. Ferver agua a 100 graus Celsius.")
        
    @abstractmethod
    def misturar(self): pass
        
    @abstractmethod
    def servir(self): pass
        
        
class Cafe(BebidaQuente):
    def misturar(self):
        print('2. Passando agua prossurizada pelo pô do cafe muido.')
        
    def servir(self):
        print("3. Servir em chiraca pequena.")
        
class Cha(BebidaQuente):
    def misturar(self):
        print("2. Mergulhando o sache de ervas na agua.")
        
    def servir(self):
        print("3. Servindo com canela de porcelana com limao.")
        
class Leite(BebidaQuente):
    def misturar(self):
        print("2. Passando vapor pressonizado pelo bico de leite.")
        
    def servir(self):
        print("3. Servindo na caneta grande, ja com cafe. ")
        
        