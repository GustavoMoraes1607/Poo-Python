from abc import ABC, abstractmethod
from rich import print
from rich.table import Table

class Transporte(ABC):

    def __init__(self, dist, frete=0):
        self.dist = dist
        self.frete = frete

    @abstractmethod
    def calc_frete(self):
        pass

class Moto(Transporte):
    fator = 0.50

    def calc_frete(self):
        self.frete = Moto.fator * self.dist
        return f"R${self.frete:.2f}"

class Caminhao(Transporte):
    fator = 1.20

    def calc_frete(self):
        if self.dist < 50:
            return f"Raio mínimo de 50Km"
        else:
            self.frete = Caminhao.fator * self.dist
            return f"R${self.frete:.2f}"

class Drone(Transporte):
    fator = 9.50

    def calc_frete(self):
        if self.dist > 10:
            return f"Raio máximo de 10Km"
        else:
            self.frete = Drone.fator * self.dist
            return f"R${self.frete:.2f}"