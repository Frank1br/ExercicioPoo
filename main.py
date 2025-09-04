from Funcionario import Funcionario
from Comissionado import Comissionado

funcionarioComum = Funcionario(1, "Frank", 41.20, 160)
funcionarioComissionado = Comissionado(2, "Patrick", 39.50, 160, 5000)

print("=== Funcionário Comum ===")
funcionarioComum.exibirFuncionario()

print("--------------------------------------------------")

print("=== Funcionário Comissionado ===")
funcionarioComissionado.exibirComissionado()
