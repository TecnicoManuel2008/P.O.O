from rich import print

class Caneta:
    def __init__(self, cor="azul"):
        escolha = ""
        match cor.lower().strip():
            case "azul":
                escolha = "[blue]"
            case "vermelho" | "vermelha":
                escolha = "[red]"
            case "verde":
                escolha = "[green]"
            case _:
                escolha = "[white]"
                
        self.cor = escolha
        self.tampada = True
        
    def escrever(self, msg):
        if self.tampada:
            print(f":prohibited: A  {self.cor}Caneta[/] Esta tampada")
        else:
            print(f"{self.cor}{msg}[/]", end="")
        
    def quebrar_linha(self, qts = 1): 
        print("\n" * qts, end="")
        
    def tampar(self): 
        self.tampada = True
        
    def destampar(self): 
        self.tampada = False
        
        
c1 = Caneta("Azul")
c2 = Caneta("vermelha")
c3 = Caneta("verde")

c1.destampar()
c2.destampar()
c3.destampar()

c1.escrever("Ola mundo! ")
c1.quebrar_linha(7)
c2.escrever('Funciona')

c2.quebrar_linha(99)
c3.escrever("Muito bom")

