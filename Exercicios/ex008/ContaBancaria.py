class ContaBancaria:
    """ 
    Crio uma classe bancaria e permite fazer saques e deposito
    """
    def __init__(self, id, nome, saldo):
        self.id = id # publico (+)
        self._titular = nome # Protegido (#)
        self.__saldo = saldo # Privado (-)
        
        print(f"Conta {self.id} Criada com sucesso. Saldo atual de R${self.__saldo:,.2f}")
            
    def __str__(self):
        #return f"A conta {self.id} do {self.titular} tem R${self.saldo:,.2f} de saldo"
        return f"Estado actual da conta: {self.__dict__}"
        
    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Deposito de R${valor:,.2f} autorizado na conta {self.id} ")
            
    def sacar(self, valor):
        valor = abs(valor)
        if valor > self.__saldo:
           print(f'Saque NEGADO de R${valor:,.2f} na conta {self.id}: SALDO INSUFICIENTE')
        else:
            self.__saldo -= valor
            print(f"Saque de R${valor:,.2f} autorizado na conta {self.id}")
                