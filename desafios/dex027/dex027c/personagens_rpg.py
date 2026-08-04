from abc import ABC, abstractmethod
from rich import print
import random


class Personagens(ABC):
    def __init__(self, nome, vidas):
        self.nome = nome
        self.vidas =  vidas
        self.golpes = []
        
    def atacar(self, alvo, forca = 50):
        if self.vidas > 0 and alvo.vidas > 0:
            # Vai rolar o golpe
            golpe = self.golpes[random.randrange(0, len(self.golpes))]
            print(f"[green]{self.nome}[/][{self.vidas}] atacou [red]{alvo.nome}[/][{alvo.vidas}] com um [blue]{golpe}[/] de forca {forca}")
            alvo.receber_dano(forca)
        else:
            print(f"O ataque {self.nome} -> {alvo.nome} na pode acontecer! ")
        
    def _receber_dano(self, dano):
        fator = random.randint(0, dano)
        self.vidas -= fator
        if self.vidas < 0:
            self.vidas = 0
        print(f'[blue]{self.nome}[/] recebeu [red]{fator}[/] de dano ')
        
    @abstractmethod
    def curar(self):
        pass
    
 
class Guerreiro(Personagens):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Golpe de machado", "Pulo giratorio"]
        
    def curar(self):
        fator = random.randint(0, 100)
        self.vidas += fator
        print(f"[blue]{self.nome}[/] Enroliu uma atadura nos fermintos e [green]recuperou {fator} [/]pontos de vida.")
    

class Mago(Personagens):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de fogo", "Raio de luz", "Magia estatica"]
        
    def curar(self):
        fator = random.randint(0, 100)
        self.vidas += fator
        print(f"[blue]{self.nome}[/] fez um magia de cura e [green]recuperou {fator} [/]de vida")
    
    