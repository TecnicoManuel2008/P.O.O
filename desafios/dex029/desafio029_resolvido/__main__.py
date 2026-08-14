from dex029 import Diario
from rich import print, inspect

def main():
    d = Diario()
    
    d.escrever("Essa e a primeira messagem! ")
    d.escrever("Estou aprendendo python! ")
    d.senha = "teste04"
    try:
        d.ler("teste04")
    except Exception as dx:
        print(f"Erro: {dx} ")
    
    #inspect(d, private=True, methods=True)
    
if __name__ == '__main__':
    main()
    