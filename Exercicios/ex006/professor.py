from pessoa import Pessoa

class Professor(Pessoa):
    def __init__(self, nome, idade, especializacao, nivel):
        self.especializacao= especializacao
        self.nivel= nivel
        super().__init__(nome, idade)
        
    def dar_aula(self):
        print(f'{self.nome} comecou a dar aula! ')

