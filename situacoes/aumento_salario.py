salario = float(input("Digite o valor do salário atual: R$ "))
porcentagem = float(input("Digite a porcentagem de aumento (%): "))
aumento = salario * porcentagem / 100
novo = salario + aumento
print(f"Valor do aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo:.2f}")
