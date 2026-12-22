n1 = float(input("Digite um número: "))
n2 = float(input("Digite outro: "))
if n1 < n2:
    print(f"O número {n1} é menor que o {n2}.")
elif n2 < n1:
    print(f"O número {n2} é menor que o {n1}.")
else:
    print("Os números são iguais.")
