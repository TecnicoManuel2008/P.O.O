from pessoa import Pessoa

class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        self.cargo= cargo
        self.setor= setor
        super().__init__(nome, idade)
        
    def bater_pontos(self):
        print(f"{self.nome} acabou de bater ponto! ")
        
        