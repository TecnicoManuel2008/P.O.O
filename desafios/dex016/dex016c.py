""" correcao do exercicio 16 """
from rich import print
from rich import inspect

class Funcionario:
    # Atribudo de Classe
    empresa = "Curso em video"
    
    def __init__(self, nome, setor, cargo):
        # Atributo de instancia
        self.nome = nome
        self.setor = setor
        self.cargo = cargo
        
    def apresentacao(self) -> str:
        return f":handshake:Ola, sou  [blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {Funcionario.empresa}"

# muda o nome da empresa
# Funcionario.empresa = "Hostnet"
    
c1 = Funcionario("Maria", "Administracao", "Diretora")
print(c1.apresentacao())
c1.empresa = "Estudonauta"

# print(c1.__dict__)
# print(c1.__getstate__())
# inspect(c1, methods=True, dunder=True)

inspect(c1)

c2 = Funcionario('Pedro', 'TI', 'Programacao')
print(c2.apresentacao())
          
inspect(c2)
