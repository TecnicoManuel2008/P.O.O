class Termostato:
    
    def __init__(self):
        self.__temperatura = 24
        
    @property
    def temperatura(self):
        return self.__temperatura
        
    @temperatura.setter
    def temperatura(self, valor):
        if valor > 16 and valor < 30:
           for c in range(16, 30, 0.5):
               print(c)
           self.__temperatura = valor
        elif valor < 16:
            self.__temperatura = 16
        elif valor > 30:
            self.__temperatura = 30
    
    @property
    def ftemperatura(self):
        return f"{self.__temperatura}°C"
        
    @ftemperatura.setter
    def ftemperatura(self, valor):
        pass
        