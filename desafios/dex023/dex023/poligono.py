from abc import ABC, abstractmethod
from rich import print, inspect
import math

# classe abstrata 
class Poligono(ABC):
    
    def __init__(self, qtd_lados) -> None:
        self.qtd_lados: int = qtd_lados
        
    @abstractmethod
    def perimetro(self):
        pass
        
    @abstractmethod
    def area(self):
        pass
        

class Quadrado(Poligono):
    def __init__(self, lado)-> None:
        self.lado: int = lado
        super().__init__(lado)
        
    def perimetro(self) -> float:
        return self.lado * 4
        
    def area(self) -> float:
        return self.lado ** 2
        
        
class Circulo(Poligono):
    def __init__(self, raio):
        self.raio:float = raio
        super().__init__(raio)
        
    def perimetro(self) -> float:
        return round(math.pi, 2) * 2 * self.raio
    
    def area(self) -> float:
        return  round(math.pi, 2) * (self.raio ** 2)
        
