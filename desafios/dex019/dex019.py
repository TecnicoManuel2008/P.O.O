from rich import print
from time import sleep

class Livro:
    def __init__(self, titulo, paginas):
        self.thema = titulo
        self.pag = paginas
        self.init = 1
        self.avanca = False
        print(f":book:  [blue]voce acabou de abrir o livro[red]{self.thema}[/] com [green]{self.pag} paginas[/] no total.Voce esta agora na [yellow]pagina 1[/][/]")
           
    def avancar_paginas(self, pag):
        self.avanca = True
        c = 0
        for c in range(self.init, pag):
            print(f"Pag{c+1} :play_button:",flush=True,end=" ")
            sleep(1)
            c += 1
           
        self.init = c
        print(f"[blue]  Voce avancou  {pag} e agora esta na [yellow] pagina {pag+1}[/][/]")
        
        
l1 = Livro("10 coisas que aprendi", 20)
l1.avancar_paginas(5)
l1.avancar_paginas(10)
