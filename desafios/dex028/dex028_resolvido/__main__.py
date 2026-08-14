from dex028 import *
from rich import print

def main():
    t = Termostato()
    try:
        t.temperatura = 22
    except Exception as e:
        print(f'Houve um erro: {e} ')
        
    print(f"A temperatura actual e de {t.ftemperatura}")
    
if __name__ == '__main__':
    main()
    