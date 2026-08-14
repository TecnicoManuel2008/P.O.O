from dex033 import Pessoa, Aluno
#from rich import print, inspect
from rich.traceback import install

install()

def main():
    a1 = Aluno("Pedro", 2008, "ADM")
    a1.add_curso(7)
    #inspect(a1, private=True, methods=True)
    
    
if __name__ == "__main__":
    main()
    