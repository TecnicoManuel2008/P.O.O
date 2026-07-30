from rich.panel import Panel
from rich import print
from rich.box import ASCII

class Produto:
    def __init__(self, nome, preco):
        self.produto = nome
        self.preco = preco
        
    def etiqueta(self):
        etiqueta = Panel(self.produto, box=ASCII, title="Produto", width=30)
        print(etiqueta)

p1 = Produto('iPhone 17 pro max', 21_000_000)
p1.etiqueta()     
        