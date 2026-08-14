from dex030 import Credencial

def main():
    c = Credencial()
    
    c.senha = "CeV@"
    print(c.senha)
    
    print(c.validar("Teste123"))
    
if __name__ == '__main__':
    main()