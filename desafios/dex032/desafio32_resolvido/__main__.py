from dex032 import ContaBancaria
from rich import inspect , print
def main():
    cc = ContaBancaria(000, "Gustavo", 1000)
    
    print("Vou tentar sacar! ")
    cc.sacar(590)
    
    print('Tentando mudar nome:...')
    cc.nome = 'Pedro'
    
    inspect(cc, private=True, methods=True)
    
if __name__ == '__main__':
    main()
    
    