from Funcionario import Funcionario

class Comissionado(Funcionario):
    def __init__(self, codigo, nome, valorHora, horasTrabalhadas, totalVendasRealizadas):
        super().__init__(codigo, nome, valorHora, horasTrabalhadas)
        self.totalVendasRealizadas = totalVendasRealizadas

    def calcularSalario(self):
        salarioBase = super().calcularSalario()
        comissao = self.totalVendasRealizadas * 0.05
        return salarioBase + comissao
    
    def exibirComissionado(self):
        super().exibirFuncionario()
        print(f"Total de Vendas Realizadas: R$ {self.totalVendasRealizadas:.2f}")
        print(f"Salário com Comissão: R$ {self.calcularSalario():.2f}")
