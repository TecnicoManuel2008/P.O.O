from rich import inspect

# Classe generalizada
class Pessoa:
    def __init__(self, nome = "", idade = 0):
        self.nome = nome
        self.idade = idade
        
    def fazer_aniversario(self):
        self.idade += 1
        
#Classes especializadas ou classes Filhas
class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso= curso
        self.turma= turma
    
    def fazer_matricula(self):
        print(f"O Aluno(a) {self.nome} Acabou de fazer matricula")
        
  
class Professor(Pessoa):
    def __init__(self, nome, idade, especializacao, nivel):
        self.especializacao= especializacao
        self.nivel= nivel
        super().__init__(nome, idade)
        
    def dar_aula(self):
        print(f'{self.nome} comecou a dar aula! ')


class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        self.cargo= cargo
        self.setor= setor
        super().__init__(nome, idade)
        
    def bater_pontos(self):
        print(f"{self.nome} acabou de bater ponto! ")
        
        
a1 = Aluno("Jose", 17, "Informatica", "T01")
#print(a1.__dict__)
a1.fazer_aniversario()
a1.fazer_matricula()

#inspect(a1, methods=True)

p1 = Professor("Samuel", 37, "Biologia", "Mestrado")
p1.fazer_aniversario()
p1.dar_aula()
#inspect(p1, methods=True)

f1 = Funcionario("Maria", 27, "Secretaria", "secretaria")
f1.bater_pontos()
