from ex010 import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("Pedro", "Ingles")
    av1.nota = 99.6
    print(f"{av1.nome} tirou {av1.nota} em {av1.disciplina}")
    
    inspect(av1, private=True)
    
if __name__ == "__main__":
    main()
    