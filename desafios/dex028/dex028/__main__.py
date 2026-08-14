from termostato import Termostato
from rich import print, inspect

def main():
    t = Termostato()
    
    t.temperatura = 99
    
    print(f"A temperatura e {t.ftemperatura}")
if __name__ == "__main__":
    main()
    
    