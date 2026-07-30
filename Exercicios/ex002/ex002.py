
class Conta:
    def __init__(self, id, nome, saldo):
        self.nome = nome
        self.saldo = saldo
        if self.saldo <= 356:
            self.vazio = False
        else:
            self.vazio /= False
            
    def sacar(self, dinheiro):
        if self.vazio:
           print("Sem dinheiro no caixa! ") 
        else:
           if dinheiro > self.saldo:
              print("Quantia muito elevada! ")
           else:
               self.saldo -= dinheiro
               print('Dinheiro sacado! ')
     
    def Informacoes(self):
        print(f"Usuario: {self.nome}\nSaldo actual: {self.saldo}\n.")         
        

# programa principale
usuario = Conta("Jose F. Ricardo", 100000)
usuario2 = Conta("Julia Verndandez silly", 20000)

usuario.sacar(20000)
usuario.Informacoes()

usuario2.sacar(1000)
usuario2.Informacoes()

   