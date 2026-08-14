class Termostato:
    def __init__(self):
        self.__temperatura = 24
        
    @property
    def temperatura(self):
        return self.__temperatura
        
    @temperatura.setter
    def temperatura(self, valor):
        if valor > 16 and valor < 30:
            if (valor - 0.5) == int(valor):
                self.__temperatura = valor
            else:
                raise ValueError(f"Temperatura de {valor}°C Invalida! ")
        elif valor < 16:
            self.__temperatura = 16
        elif valor > 30:
            self.__temperatura = 30

    @property
    def ftemperatura(self):
        return f"{self.__temperatura}°C"