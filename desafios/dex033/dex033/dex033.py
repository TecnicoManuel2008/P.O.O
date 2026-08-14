from abc import ABC
from datetime import datetime

class Pessoa(ABC):
    def __init__(self, nome: str, nascimento: int):
        self._nome = nome
        self._nascimento = nascimento
        
    @property
    def nascimento(self):
        return self._nascimento
        
    @nascimento.setter
    def nascimento(self, ano):
        if ano > datetime.now().year or ano < 1920:
            raise ValueError(f"Ano {ano} é invilido! ")
        self._nascimento = ano
        
    @property
    def idade(self):
        return datetime.now().year - self._nascimento
        
    @idade.setter
    def idade(self, v):
        raise PermissionError('Voce nao pode alterar a idade. Mude o ano de nascimento')
        
        
class Aluno(Pessoa):
    def __init__(self, nome: str, ano: int, curso: str):
        super().__init__(nome, ano)
        self.cursos_oficiais = ["ADM", "ADS", "ENG", "CONT"]
        self._curso = curso
    
    @property
    def curso(self):
        return self._curso
        
    @curso.setter
    def curso(self, curso: str):
        if curso.upper() not in self.cursos_oficiais:
            raise ValueError(f'O curso {curso} nao esta na lista de cursos oficiais.')
        self._curso = curso
        
    def add_curso(self, curso: str):
        if not isinstance(curso, str):
            raise TypeError('Nome do curso invalido! ')
        if curso.upper() not in self.cursos_oficiais:
           self.cursos_oficiais.append(curso.upper())
    