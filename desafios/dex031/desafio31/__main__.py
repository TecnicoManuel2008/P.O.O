from dex031 import Retangulo
from rich import inspect, print

def main():
    r = Retangulo(7, "")
    print(r.medidas)
    
    inspect(r, methods=True, private=True)
    
    
if __name__ == "__main__":
    main()
    