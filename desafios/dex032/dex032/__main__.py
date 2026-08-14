from dex032 import ContaBancaria
from rich import inspect, print

def main():
    print("Criando a conta:...")
    ct = ContaBancaria(123, "Gustavo", 1000)
    
    print("Realisar deposito:...")
    ct.depositar(500)
    
    print('Realisar saque:...')
    ct.sacar(200, "Gafanhoto")
    print(ct)
    ct.nome = "Gaston"
    
    inspect(ct, private=True, methods=True)
if __name__ == "__main__":
    main()
    