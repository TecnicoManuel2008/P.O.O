from rich.box import ASCII
from rich.panel import Panel
from rich import print

class Produto:
    
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
        
    def __str__(self):
        return f"{self.nome} custa R${self.preco:,.2f}"
        
    def etiqueta(self) -> None:
        conteudo = f"{self.nome.center(30, ' ')}"
        conteudo += f"{'.' * 30}"
        precof = f'R${self.preco:,.2f}'
        conteudo += f"{precof.center(30, '.')}"
        
        etiqueta = Panel(conteudo, box=ASCII, title="Produto", width=34)
        print(etiqueta)

        
p1 = Produto("iPhone 17 Pro max " , 25_000_65)
p2 = Produto("NoteBook Gwen", 8_000_00)

p1.etiqueta()
p2.etiqueta()

