from abc import ABC, abstractmethod
from rich.panel import Panel
from rich import print
from rich.box import ASCII

class Funcionario(ABC):
    inss = 7.5
    salario_min = 1612
    def __init__(self, nome, sal_bruto):
        self.nome = nome
        self.salario_bruto = sal_bruto
        self.salario: int
            
    @abstractmethod
    def calcular_salario(self):
        pass
        
    def analisar_salario(self):
        conteudo = f"O salario de [blue]{self.nome}[/]  ([purple]{type(self).__name__}[/]) e de "
        conteudo += f"\n[green]R${self.salario:.2f}[/] e corresponde a [yellow]{self.salarios_min:.1f} Salarios minimos[/]"
        
        panel = Panel(conteudo, title="Analise de Salario", box=ASCII, width=49)
        print(panel)
        
        
class FuncionarioHorista(Funcionario):
    def __init__(self, nome, valor_hora, qtd_horas):
        self.valor_hora = valor_hora
        self.horas_trab = qtd_horas
        self.salario_bruto = self.valor_hora * self.horas_trab
        
        super().__init__(nome, self.salario_bruto)
        
    def calcular_salario(self):
        INSS = self.salario_bruto * (Funcionario.inss/100)
        self.salario = self.salario_bruto - INSS
        self.salarios_min = self.salario / Funcionario.salario_min
        
        
class FuncionarioMensalista(Funcionario):
    def __init__(self, nome, salario_bruto):
        super().__init__(nome, salario_bruto)
    
    def calcular_salario(self):
        INSS = self.salario_bruto * (Funcionario.inss/100)
        self.salario = self.salario_bruto - INSS
        self.salarios_min = self.salario / Funcionario.salario_min
        
        
        
