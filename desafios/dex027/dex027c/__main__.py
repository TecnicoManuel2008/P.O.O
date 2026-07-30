from personagens_rpg import *
from rich import print, inspect

def main():
    p1 = Guerreiro("Pikashu", 1000)
    p2 = Mago("Panda", 200)
    
    p1.atacar(p2, 100)
    p2.atacar(p1, 500)
    p2.curar()
    p1.curar()
    
if __name__ == "__main__":
    main()