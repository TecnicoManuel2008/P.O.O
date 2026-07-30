from transportes import *

from rich import print, inspect
from rich.table import Table
from rich.box import ASCII

def main():
    dist = 93
    
    entrega = Caminhao(dist)
    
    viagem = (Moto(dist), Caminhao(dist), Drone(dist))
    Fretes = Table(title="Tabela de Fretes", box=ASCII)
    
    Fretes.add_column("Distancia")
    Fretes.add_column("Tipo")
    Fretes.add_column("Fretes")
    
    for viag in viagem:
        Fretes.add_row(f"{dist}km", type(viag).__name__, f"{viag.calc_frete()}")
        
    print(Fretes)

    
    print(f'Frete de {type(entrega).__name__} em {dist}km = {entrega.calc_frete()}')
    
if __name__ == "__main__":
    main()