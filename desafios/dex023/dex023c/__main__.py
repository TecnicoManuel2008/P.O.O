from poligono import *
from rich import print, inspect
from math import pi

def main():
    p1 = Quadrado(20)
    
    #inspect(p1, methods=True)
    print(f"Perimetro = {p1.perimetro():.1f} mm")
    print(f'Area = {p1.area():.1f} mm ')
    
    c = Circulo(12)
    print(f"Um cirsculo de {c.raio} tem {c.perimetro():.1f}cm de perimetro.")
    print(f"Um circulo de {c.raio} tem {c.area():.1f}cm de area.")
        
    inspect(c, methods=True)
    
    
if __name__ == "__main__":
    main()
    