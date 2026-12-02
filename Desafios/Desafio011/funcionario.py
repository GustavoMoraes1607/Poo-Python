from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel

class Funcionario(ABC):

    sal_min = 1612
    inss = 7.5

    def __init__(self, nome = None):
        self.nome = nome
        self.sal_bruto = 0
        self.salario = 0

    @abstractmethod
    def calc_sal(self):
        pass

    def analisar_sal(self):
        base = self.salario / self.sal_min

        mensagem = f"O salário de [blue]{self.nome} ({self.__class__.__name__})[/] é de [green]R${self.salario:.2f}[/] e corresponde a [red]{base:.1f} salários mínimos[/]."
        painel = Panel(mensagem, title="Análise de salário", width=50, style="yellow")
        print(painel)

class Horista(Funcionario):

    def __init__(self, nome, valor_hora = 7.37, horas_trab = 220):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trab = horas_trab
        self.sal_bruto = self.horas_trab * self.valor_hora

    def calc_sal(self):
        self.salario = self.sal_bruto - (self.sal_bruto * self.inss / 100)
        return self.salario

class Mensalista(Funcionario):

    def __init__(self, nome, sal_bruto = Funcionario.sal_min):
        super().__init__(nome)
        self.sal_bruto = sal_bruto

    def calc_sal(self):
        self.salario = self.sal_bruto - (self.sal_bruto * self.inss / 100)
        return self.salario

