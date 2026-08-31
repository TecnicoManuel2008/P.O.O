from classes import *

def main():
    a = Cachorro("Bandit")
    b = Gato('Mouse')
    c = Pato("Donald")
    d = Galinha('Pintadinha')
    e = Spitz('Luluzinha')
    f = PitBull('Guerreiro')
    
    
    e.emitir_som()
    f.emitir_som()
    d.emitir_som()
    c.emitir_som()
    b.emitir_som()
    a.emitir_som()
    
    
if __name__ == '__main__':
    main()
    
    