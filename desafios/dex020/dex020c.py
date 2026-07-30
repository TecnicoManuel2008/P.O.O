from rich.panel import Panel
from rich import print, inspect
from rich.box import ASCII

class Gamer:
    
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = list()
        
    def add_favoritos(self, game):
        self.favoritos.append(game)
        self.favoritos = sorted(self.favoritos, key=str.lower)
    
    def ficha(self):
        conteudo = f"Nome real: [black on blue]{self.nome}[/]"
        conteudo += f"\nJogos favoritos:"
        for num, game in enumerate(self.favoritos):
            conteudo += f"\n:video_game:  [blue]{game}[/]"
        painel = Panel(conteudo, box=ASCII, width=40, title=f"Jogador <{self.nick}>")
        print(painel)
        
j1 = Gamer("Fabricio da silva", "detonador2025")
 
j1.add_favoritos("Sonic")
j1.add_favoritos("Mario Bross")
j1.add_favoritos("God of war")
j1.add_favoritos("Fortinate")

j1.ficha()

j2 = Gamer("Olivia Souza", "peach_raivosa")

j2.add_favoritos("Marrio Bross")
j2.add_favoritos("Call of Duty")
j2.ficha()
