from rich import print,inspect
from poligono import *

def main():
    p1 = Circulo(12)

    print(f'Poligono = {p1.perimetro():.1f}')
    print(f"Area = {p1.area():.1f}")
    
if __name__ == "__main__":
    main()
    