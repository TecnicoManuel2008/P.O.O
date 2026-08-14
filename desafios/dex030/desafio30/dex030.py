
class Credencial:
    def __init__(self, senha="CeV"):
        self.__hash = hash(senha)
        
    @property
    def senha(self):
        return self.__hash
        
    @senha.setter
    def senha(self, chave):
        self.__hash = hash(chave)
        
    def validar(self, chave):
        chave = hash(chave)
        if chave == self.__hash:
            print("Senha correta! ")
        else:
            print("Senha nao bate!")
            
            