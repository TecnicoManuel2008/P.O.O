from personagens_rpg import *

def main():
    p1 = Guerreiro("Kratos", 2000)
    p2 = Mago("Gold", 3000)
    
    p1.atacar(p2, 500)
    p2.curar()
    
    p2.atacar(p1, 705)
    p1.atacar(p2, 200)
    
    p1.atacar(p2, 500)
    p1.atacar(p2, 6000)
    p2.atacar(p1, 8000)
    
if __name__ == "__main__":
    main()
    
    