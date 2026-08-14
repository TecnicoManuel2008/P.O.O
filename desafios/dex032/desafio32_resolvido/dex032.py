from hashlib import sha256

class ContaBancaria:
    """ 
    Crio uma classe bancaria e permite fazer saques e deposito
    """
    def __init__(self, id: int, nome: str = None, saldo: float = 0, chave: str = None):
        self._id = id # protegido (#)
        self._titular = nome # Protegido (#)
        self.__saldo = saldo # Privado (-)
        if chave is None:
           chave = self.pedir_senha()
        self.__hash = sha256(chave.encode('utf-8')).hexdigest()
        print(f"Conta {self._id} Criada com sucesso. Saldo atual de R${self.__saldo:,.2f}")
            
    def pedir_senha(self) -> str:
        from pwinput import pwinput
        
        while True:
            senha = str(pwinput('Senha: ')).strip()
            if len(senha) >= 6:
               break
                
        return senha
    
    def validar_senha(self, chave: str) -> bool:
        usuario = sha256(chave.encode('utf-8')).hexdigest()
        if usuario == self.__hash:
            return True
        else:
            return False
            
    def __str__(self):
        #return f"A conta {self._id} do {self.titular} tem R${self.saldo:,.2f} de saldo"
        return f"Estado actual da conta: {self.__dict__}"
        
    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Deposito de R${valor:,.2f} autorizado na conta {self._id} ")
            
    def sacar(self, valor: float, chave: str = None):
        valor = abs(valor)
        if chave is None:
            chave = self.pedir_senha()
        if self.validar_senha(chave):
           if valor > self.__saldo:
              print(f'Saque NEGADO de R${valor:,.2f} na conta {self._id}: SALDO INSUFICIENTE')
           else:
              self.__saldo -= valor
              print(f"Saque de R${valor:,.2f} autorizado na conta {self._id}")
                  
        else:
            print('Saque nao confere!. Senha nao autorizada! ')
            
    @property
    def nome(self):
        return self._titular
        
    @nome.setter
    def nome(self, novonome: str = None):
        chave = self.pedir_senha()
        
        if self.validar_senha(chave):
           if len(novonome) >= 5:
               self._titular = novonome
        else:
           print('Senha nao confere!. ')
           
                        