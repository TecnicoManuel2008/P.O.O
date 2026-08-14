from rich import print
class Diario:
    def __init__(self, senha="CeV!@"):
        self.__segredos = []
        self.__senha = senha
        
    # Metodos Acessores
    def escrever(self, msg: str): # getter
        self.__segredos.append(msg)
        
    def ler(self, senha: str=None): # setter
        if senha == self.__senha:
           print("[green] Diario liberado [/]")
           for c in self.__segredos:
               print(f"-- {c}")
        else:
            raise PermissionError('Senha invalida! ')
           
           