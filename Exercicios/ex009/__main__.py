from ex009 import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("Pedro", "Ingles")
    av1.set_nota(9.7)
    
    print(av1.get_nota())
    
    # inspect(av1, private=True)
    
if __name__ == "__main__":
    main()
    