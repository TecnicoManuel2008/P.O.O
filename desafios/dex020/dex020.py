from rich import print
from rich.panel import Panel
from rich.box import ASCII

class Gamer:
    
    def __init__(self, nome, nick):
        #  Atributos de instancia
        self.nome = nome
        self.nick = nick
        self.jogos = []
        
    def add_favoritas(self, nome):
        self.jogos.append(nome)
        
    def ficha(self):
        conteudo = f"Nome real: [black on blue]{self.nome} [/]\n"
        conteudo += "Jogos faboritos: \n"
        for jg in sorted(self.jogos):
            conteudo += f":video_game:  [bold blue]{jg}[/]\n"
        panel = Panel(conteudo, title=f"Jogador <{self.nick}>", box=ASCII, width=46)
        print(panel)
        
j1 = Gamer("Fabricio da Silva", "detonador2025")

j1.add_favoritas('Mario Bros')
j1.add_favoritas("Sonic")
j1.add_favoritas("God of war")
j1.add_favoritas('Fortinate')

j1.ficha()

j2 = Gamer('Olivia Souza', "peach_raivosa")

j2.add_favoritas("Mario Bross")
j2.add_favoritas('Call of Duty')
j2.ficha()
