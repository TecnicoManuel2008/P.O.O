from abc import ABC, abstractmethod
from random import choice, randint
from rich import print

class Personagens(ABC):
     # golpes: tuple = ("Cabelo da furia", "Soco", "Pulo giratorio", "Atracao celestial", "Bola de fogo", "Buberangue kratonico")
      
     golpes = ["Soco", "Pulo giratorio"]
     def __init__(self, nome, vidas):
         self.nome = nome
         self.vidas = vidas
         self.forca: int
              
     def atacar(self, alvo, forca):
         self.forca = forca
         golpe = choice(Personagens.golpes)
         print(f"[bold green]{self.nome}[/]({self.vidas}) atacou [bold red]{alvo.nome}[/]({alvo.vidas}) com um [bold blue]{golpe}[/] de forca {forca}")
         self.receber_danos(alvo)
         
         if self.morreu():
              print(f"[bold red]{alvo.nome}[/] morreu na guerra! ")
              exit()
         print('~' * 6u0)
              
     def receber_danos(self, dano):
         self.danos = randint(0, self.forca)
         dano.vidas -= self.danos
         print(f"[bold blue]{dano.nome}[/]  recebeu [bold red] dano de {self.danos}[/]")
         
     def morreu(self):
          if self.vidas <= self.danos:
              return True
          else: return False
      
     @abstractmethod
     def curar(self):
         pass
         
         
class Guerreiro(Personagens):
    def __init__(self, nome, vidas):
         super().__init__(nome, vidas)
         
    def curar(self):
        pontos = randint(0,100)
        self.vidas += pontos
        print(f"[bold blue]{self.nome}[/]  enrolou uma atadura nos fermintos e [bold green]recuperou {pontos} pontos[/]  de vida! ")
        
        
class Mago(Personagens):
    def __init__(self, nome , vidas):
         super().__init__(nome, vidas)
         
    def curar(self):
        pontos = randint(0, 100)
        self.vidas += pontos
        print(f"[bold blue]{self.nome}[/] faz uma Magia de cura pra [bold green]recuperar {pontos} pontos[/]  de vida")
        
        