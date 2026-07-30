from rich import print

class Caneta:
    
    def __init__(self, cor):
        if cor == "azul":self.cor = "[blue]"
        elif cor == "vermelha":self.cor = "[red]"
        elif cor == "verde":self.cor = "[green]"
        self.tampado = True
        
    def destampar(self):
        self.tampado = False
        
    def tampar(self):
        self.tampado = True
        
    def escrever(self, texto):
        if not self.tampado:
           print(f"{self.cor}{texto}[/]", end=" ")
        else:
            print(f":prohibited:  A  {self.cor}Caneta[/] esta tampada!")
                        
    def quebrar_linha(self, n = 1):
        print("\n" * n)
        
        
c1 = Caneta("azul")
c2 = Caneta("vermelha")
c3 = Caneta("verde")

c1.destampar()
c2.destampar()
c3.destampar()

c1.escrever('Ola, tudo bem?')
c1.quebrar_linha(2)

c2.escrever("Ola, Gafanhoto!")
c3.escrever("Vamos exercitar!")
