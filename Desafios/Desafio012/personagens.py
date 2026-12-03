from abc import ABC, abstractmethod
from rich import print, inspect
import random

class Personagem:

    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []

    def atacar(self, alvo, forca):
        self.alvo = alvo
        self.forca = forca
        golpe = random.choice(self.golpes)

        if self.vida > 1 and self.alvo.vida >= 1:
            print(f":crossed_swords: [green]{self.nome}[/]({self.vida}HP) atacou [red]{alvo.nome}[/]({alvo.vida}HP) com um(a) [blue]{golpe}[/] usando {forca} de força!")
            print(f"--- [blue]{alvo.nome}[/]({alvo.vida}HP) recebeu [red]{self.receber_dano()} de dano![/] ({alvo.vida}HP) ---\n")
        if self.alvo.vida < 1:
            return print(f"[green]{self.nome}[/] matou [red]{self.alvo.nome}[/]!\n\n\n")

    def receber_dano(self, dano=0):
        dano = random.randint(0, self.forca)
        self.alvo.vida = self.alvo.vida - dano
        if self.alvo.vida < 1:
            self.alvo.vida = 0
        return dano


    @abstractmethod
    def curar(self):
        pass

class Guerreiro(Personagem):

    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Chute", "Golpe de espada", "Cabeçada", "Joelhada"]

    def curar(self):
        valor_cura = random.randint(1, 100)
        self.vida += valor_cura

        if self.vida > 1:
            print(f":heart: [yellow][green]{self.nome}[/] enrolou uma bandagem e [blue]curou {valor_cura}HP[/], ficando com [green]{self.vida}HP[/].[/] :heart:\n")

class Mago(Personagem):

    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de fogo", "Chuva de meteoros", "Rio de lava", "Fenix incandescente"]

    def curar(self):
        valor_cura = random.randint(1, 100)
        self.vida += valor_cura

        if self.vida > 1:
            print(f":heart: [yellow][green]{self.nome}[/] usou uma magia e [blue]curou {valor_cura}HP[/], ficando com [green]{self.vida}HP[/].[/] :heart:\n")



