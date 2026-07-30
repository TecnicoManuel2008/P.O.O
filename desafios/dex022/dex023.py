from rich import print
from rich.box import ASCII
from rich.panel import Panel

class controle:
    
     def __init__(self):
        self.canal = 1
        self.volume = 0
        self.ligado = False
        self.simbolo = " "
        
     def messagem_tv(self):
         if not self.ligado:
             painel = Panel("[red]A TV esta desligada[/]", title="[ TV ]", box=ASCII, width=40)
             print(painel)
             self.botoes()
         else:
             conteudo = "CANAL = {}"
             painel = Panel("", title="[ TV ]", width=40, box=ASCII)
             self.botoes()
             

     def botoes(self):
         bt = str(input('< CH4 >  - VOL1 + '))
         if bt == "@":
            self.ligado = True
         
c1 = controle()
c1.messagem_tv()
