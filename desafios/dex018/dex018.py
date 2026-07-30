from rich.panel import Panel
from rich import print
from rich.box import ASCII

class Churrasco:
    def __init__(self, titulo, quant):
        self.titulo = titulo
        self.convi = quant
        
        self.preco = 82.40
        self.padrao = 0.400
        
    def analisar(self):
        self.comera = self.padrao / 1000
        self.recomendacao = self.padrao * self.convi
        self.custo_u = self.padrao * self.preco
        self.custo_t = self.custo_u * self.convi
        
        tabela = Panel(f"""Analisando [green]{self.titulo}[/] com [blue]{self.convi} convidados[/]
Cada participante comera {self.comera:.2f}kg e cada kg custa R${self.preco}
Recomendo [blue]Comprar {self.recomendacao:,.2f}kg[/] de carne
O custo total sera de [green]R${self.custo_t:,.2f}[/]
Cada pessoa pagara [yellow]R${self.custo_u:,.2f}[/] para participar.""",title=self.titulo, box=ASCII, width=56)
        print(tabela)

c1 = Churrasco("Churras dos Amigos", 15)
c1.analisar()

