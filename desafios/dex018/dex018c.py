# Correcao do desafio 018 

from rich.box import ASCII
from rich.panel import Panel
from rich import print

class Churrasco:
    # Atributo de class
    consumo_padrao: float = 0.400 # cada pessoa come em media 400g
    preco_kg: float = 82.40 # cada kg de carne custa 80.40
    
    def __init__(self, titulo, qtd):
        # atrubuto de instancia
        self.titulo = titulo
        self.participantes = qtd
     
    def __str__(self):
        return f"Esse é {self.titulo} com {self.participantes} pessoas participando "   

    def calcular_qtd_carne(self) -> float:
        return self.participantes * Churrasco.consumo_padrao
        
    def calcular_custo_total(self) -> float:
        return self.calcular_qtd_carne() * self.__class__.preco_kg
    
    def calcular_custo_individual(self) -> float:
        return self.calcular_custo_total() / self.participantes
        
    
    def analisar(self):
        conteudo = f"Analisando  [green]{self.titulo}[/] com {self.participantes} participantes "
        conteudo += f"\nCada participante comera {Churrasco.consumo_padrao}kg  e cada kg custa R${Churrasco.preco_kg:,.2f}"
        conteudo += f"\nRecomendo [blue]comprar {self.calcular_qtd_carne():.2f}kg[/] de carne"
        conteudo += f'\nO custo total seria de [green]R${self.calcular_custo_total():,.2f}[/]'
        conteudo += f"\nCada pessoa pagara [yellow]R${self.calcular_custo_individual():,.2f}[/] para participar"
        
        panel = Panel(conteudo, title=self.titulo, box=ASCII)
        print(panel)
        
c1 = Churrasco("Churas dos Amigos", 15)
c1.analisar()

c2 = Churrasco("Festa do fim de ano", 80)
c2.analisar()
