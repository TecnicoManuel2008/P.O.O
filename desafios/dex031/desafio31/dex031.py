class Retangulo:
    def __init__(self, base=1, altura=1):
        self._base = base
        self._altura = altura
        self._area = base * altura
        
    @property
    def base(self):
        return self._base
    
    @base.setter
    def base(self, base):
        if base < 0:
            raise ValueError("Valor invalido para a base")
        self._base = base
        
    @property
    def altura(self):
        return self._altura
    
    @altura.setter
    def altura(self, alt):
        if alt < 0:
            raise ValueError("Valor invalido para a altura")
        self._altura = alt
        
    @property
    def medidas(self):
        return f'Base = {self.base:.2f}\nAltura = {self.altura:.2f} \nArea = {self.area:.2f}'
    
    @medidas.setter
    def medidas(self, area):
        if area[0] < 0 or area[1] < 0:
            raise ValueError("Valor invalido! para as medidas")
        self._base = area[0]
        self._altura = area[1]
        
    @property
    def area(self):
        return self._base * self._altura
    