from hashlib import sha256

class ContaBancaria:
    """ 
    Crio uma classe bancaria e permite fazer saques e deposito
    """
    def __init__(self, id, nome, saldo, senha=None):
        self._id = id # publico (+)
        self._titular = nome # Protegido (#)
        self.__saldo = saldo # Privado (-)
        
        if senha == None:
           senha = self.pedir_senha()
        self.__hash = sha256(senha.encode('utf-8')).hexdigest()
    
        print(f"Conta {self._id} Criada com sucesso. Saldo atual de R${self.__saldo:,.2f}")
        
    def __str__(self):
        return f'Conta {self._id} criada com sucesso. Saldo actual de {self.__saldo:,.2f}'
            
    @property
    def nome(self):
        return self._titular
        
    @nome.setter
    def nome(self, nv):
        senha = self.pedir_senha()
        user = sha256(senha.encode('utf-8')).hexdigest()
        if user == self.__hash:
            self._titular = nv
        
    def validar_senha(self, chave: str):
        usuario = sha256(chave.encode('utf-8')).hexdigest()
        if self.__hash == usuario:
            print('Senha Correta! ')
        else:
            print("Senha nao bate! ")
        
    def pedir_senha(self) -> str:
        senha = str(input("Senha: ")).strip()
        return senha
        
    def depositar(self, valor: float):
        self.__saldo += abs(valor)
        print(f"Deposito de R${valor:,.2f} autorizado na conta {self._id}")
        
    def sacar(self, valor: float, chave: str=None):
        if chave == None:
            chave = self.pedir_senha()
        senha_hash = sha256(chave.encode('utf-8')).hexdigest()
        
        if senha_hash == self.__hash:
           self.__saldo -= valor
           print(f"Saque de R${valor:,.2f} autorizado na conta {self._id}")
        else:
           print("Senha nao confere. Saque nao autorisado! ")
            
            
        