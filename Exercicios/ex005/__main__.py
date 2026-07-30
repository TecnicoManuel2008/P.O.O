from rich import inspect
from classes005 import Aluno, Professor, Funcionario

def main():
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

if __name__ == "__main__":
    main()
    
    