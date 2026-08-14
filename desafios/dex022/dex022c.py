from rich import print, inspect
from rich.panel import Panel
from rich.box import ASCII

class ControlRemoto:
    canal_min: int = 1
    canal_max: int = 6
    volume_min:int = 1
    volume_max:int = 5
        
    def __init__(self, canal: int = 1,volume: int = 2):
        self.canal_atual:int = canal
        self.volume_atual: int= volume
        self.ligado: bool= False
            
    def ligar_desliga(self):
        self.ligado = not self.ligado
        
    def canal_mais(self):
        if self.ligado:
            if self.canal_atual == ControlRemoto.canal_max:
                self.canal_atual = ControlRemoto.canal_min
            else:
                self.canal_atual += 1
        
    def canal_menos(self):
        if self.ligado:
            if self.canal_atual == ControlRemoto.canal_min:
                self.canal_atual = ControlRemoto.canal_max
            else:
                self.canal_atual += 1
        
    def volume_mais(self): 
        if self.ligado:
            if self.volume_atual != ControlRemoto.volume_max:
                self.volume_atual += 1
        
    def volume_menos(self):
        if self.ligado:
            if self.volume_atual != ControlRemoto.volume_min:
                self.volume_atual -= 1
        
    def monstrar_tv(self):
        conteudo = ''
        if not self.ligado:
            conteudo = ':prohibited: [red]A TV esta desligada! [/]'
        else:
            conteudo = f"CANAL = "
            for canal in range(ControlRemoto.canal_min, ControlRemoto.canal_max):
                if canal == self.canal_atual:
                    conteudo += f"[black on yellow] {canal} [/] "
                else:
                    conteudo += f" {canal} "
            conteudo += '\nVOLUME = '  
            for volume in range(ControlRemoto.volume_min, ControlRemoto.volume_max+1):
                 if volume <= self.volume_atual:
                     conteudo += "[black on cyan] [/]"
                 else:
                     conteudo += "[black on white] [/]"
                     
        tv = Panel(conteudo, box=ASCII, title="[ TV ]", width=30)
        print(tv)
        
from os import system        
c = ControlRemoto(1, 1)

while True:
    c.monstrar_tv()
    comando = str(input(f'<  CH{c.canal_atual}  >   — VOL{c.volume_atual} +: '))
    match comando:
        case "@":
            c.ligar_desliga()
        case "0":
            break
        case "-":
            c.volume_menos()
        case "+":
            c.volume_mais()
        case ">":
            c.canal_mais()
        case "<":
            c.canal_menos()
    system("clear")  
