from abc import ABC, abstractmethod

# Classe generalizada
class Pessoa(ABC):
    def __init__(self, nome = "", idade = 0):
        self.nome = nome
        self.idade = idade
        
    def fazer_aniversario(self):
        self.idade += 1
    
    @abstractmethod
    def estudar(self):
        pass
    

#Classes especializadas ou classes Maes
class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso= curso
        self.turma= turma
    
    def fazer_matricula(self):
        print(f"O {self.nome} Acabou de fazer matricula")
        
    def estudar(self):
        print(f"{self.nome} Esta estudando{self.curso}")
        

class Professor(Pessoa):
    def __init__(self, nome, idade, especializacao, nivel):
        self.especializacao= especializacao
        self.nivel= nivel
        super().__init__(nome, idade)
        
    def dar_aula(self):
        print(f'{self.nome} comecou a dar aula! ')
        
    def estudar(self):
        print(f"{self.nome} especialista em {self.especializacao} no nivel {self.nivel}")

class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        self.cargo= cargo
        self.setor= setor
        super().__init__(nome, idade)
        
    def bater_pontos(self):
        print(f"{self.nome} acabou de bater ponto! ")
        
    def estudar(self):
        print(f"{self.nome} se especializa no {self.cargo} no setor {self.setor}")
        
        