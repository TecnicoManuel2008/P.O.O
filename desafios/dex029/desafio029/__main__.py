from dex029 import Diario
from rich import inspect,  print
def main():
    d = Diario("Gafanhoto")
    
    d.escrever("Primeira Messagem")
    d.escrever('Voce e um pessoa simpatica')
    d.escrever("Voce gosta de python! ")
    
    d.ler("Gafanhoto")
    
    #inspect(d, private=True, methods=True)
    
if __name__ == "__main__":
    main()