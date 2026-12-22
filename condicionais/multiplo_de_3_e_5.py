n = int(input("Digite um número: "))
if n % 3 == 0 and n % 5 == 0:
    print(f"O número {n} é múltiplo de 3 e de 5.")
elif n % 3 == 0:
    print(f"O número {n} é múltiplo apenas de 3.")
elif n % 5 == 0:
    print(f"O número {n} é múltiplo apenas de 5.")
else:
    print(f"O número {n} não é múltiplo de 3 nem de 5.")
