from abc import ABC, abstractmethod

class BebidaQuente(ABC):
    def preparar(self):
        print("----- Iniciando o Preparo -----")
        self.ferver_agua()
        self.misturar()
        self.servir()
        print("---- Bebida Pronta ----\n")
        
    def ferver_agua(self):
        print("1. Fervendo agua a 100°C. ")
        
    @abstractmethod
    def misturar(self):
        pass
        
    @abstractmethod 
    def servir(self):
        pass
    
    
class Cafe(BebidaQuente):
    def misturar(self):
        print("2. Passando agua pressorizada pelo pó muido. ")
        
    def servir(self):
        print("3. Servindo em xicara pequeno. ")
    
    
class Cha(BebidaQuente):
    def misturar(self):
        print("2. Mergulhando o saché de ervas na agua. ")
        
    def servir(self):
        print("3. Servindo na caneca de porcelana com limao. ")
    
    
class Leite(BebidaQuente):
    def misturar(self):
        print("2. Passando vapor pressorizada pelo bico de leite. ")
    
    def servir(self):
        print("3. Servindo na caneca grande , ja com cafe. ")
    
    