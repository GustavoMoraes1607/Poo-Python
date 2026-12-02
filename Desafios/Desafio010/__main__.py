from transportes import *
from rich import print
from rich.table import Table

def main():
    dist = 10

    entrega = Drone(dist)
    print(f"Frete de {type(entrega).__name__} em {dist}Km = {entrega.calc_frete()}")

    viagem = [Moto(dist), Caminhao(dist), Drone(dist)]

    tabela = Table(title="Tabela de preços")

    tabela.add_column("Distância", justify="center")
    tabela.add_column("Tipo", justify="center")
    tabela.add_column("Frete", justify="center")

    for item in viagem:
        tabela.add_row(f"{dist}Km", f"{type(item).__name__}", f"{item.calc_frete()}")

    print(tabela)

if __name__ == "__main__":
    main()


# Crie classes capazes de calcular fretes de veiculos diferentes.