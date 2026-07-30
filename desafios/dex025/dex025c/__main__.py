from transportes import *
from rich.table import Table
from rich import print, inspect
from rich.box import ASCII

def main():
    dist = 80
    viagens = [Moto(dist), Caminhao(dist), Drone(dist)]
    """
    entrega = Drone(dist)
    print(f"Frete de {type(entrega).__name__} em {dist}km = {entrega.calcular_frete()}")
    """
    
    table = Table(title="Tabela de Fretes", box=ASCII)
    
    table.add_column("Distancia")
    table.add_column("Tipo")
    table.add_column("Frete")
    
    for item in viagens:
        table.add_row(f"{dist} km", f"{type(item).__name__}", f"{item.calcular_frete()}")
        
        
    print(table)
    
if __name__ == "__main__":
    main()
    