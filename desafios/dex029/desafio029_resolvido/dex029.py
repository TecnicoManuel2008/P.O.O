from rich import print

class Diario:
    def __init__(self, senha="CeV@"):
        self.__segredos = []
        self.__senha = senha.strip()
        
    def escrever(self, msg):
        if isinstance(msg, str) and len(msg) > 0:
            self.__segredos.append(msg.strip())
        
    def ler(self, senha = None):
        if senha != self.__senha:
            raise PermissionError('Senha invalida! Voce nao pode ter meu diario')
            
        else:
            print("[green]DIARIO LIBERADO[/]")
            for segredo in self.__segredos:
                print(f"-- {segredo}")
    @property
    def senha(self):
        raise PermissionError(f"Ninguem tem permissao de ver a senha! ")
        
    @senha.setter
    def senha(self, novsenha):
        self.__senha = novsenha