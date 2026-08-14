from rich import print, inspect

class Funcionario:
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo
        
    def apresentacao(self):
        return f":handshake: Ola, sou  [green]{self.nome}[/] e sou {self.cargo} du setor de {self.setor} na empresa do curso em video! "
        
  
c1 = Funcionario("Maria", "Administracao", "Diretora")
print(c1.apresentacao())

c2 = Funcionario("Jose", "TI", "Programador")
print(c2.apresentacao())
