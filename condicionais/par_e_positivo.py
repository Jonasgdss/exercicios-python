n = int(input("Digite um número inteiro: "))
if n > 0 and n % 2 == 0:
    print("O número é positivo e par.")
elif n > 0:
    print("O número é positivo e ímpar.")
elif n % 2 == 0:
    print("O número não é positivo, mas é par.")
else:
    print("O número é negativo e ímpar.")
