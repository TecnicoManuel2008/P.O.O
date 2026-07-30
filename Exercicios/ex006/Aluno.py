from pessoa import Pessoa

#Classes especializadas ou classes Maes
class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso= curso
        self.turma= turma
    
    def fazer_matricula(self):
        print(f"O {self.nome} Acabou de fazer matricula")
        