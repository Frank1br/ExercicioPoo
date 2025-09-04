class Funcionario:
    def __init__(self, codigo, nome, valorHora, horasTrabalhadas):
        self.codigo = codigo
        self.nome = nome
        self.valorHora = valorHora
        self.horasTrabalhadas = horasTrabalhadas

    def calcularSalario(self):
        return self.valorHora * self.horasTrabalhadas
    
    def exibirFuncionario(self):
        print(f"Código: {self.codigo}")
        print(f"Nome: {self.nome}")
        print(f"Valor por Hora: R$ {self.valorHora:.2f}")
        print(f"Horas Trabalhadas: {self.horasTrabalhadas}")
        print(f"Salário: R$ {self.calcularSalario():.2f}")
