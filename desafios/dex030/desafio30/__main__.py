from dex030 import Credencial
from rich import print, inspect

def main():
    d = Credencial()
    d.senha = "CeV"
    print(d.senha)
    d.validar("CeV")
    
    inspect(d, methods=True, private=True)
    
if __name__ == "__main__":
    main()