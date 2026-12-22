nome = input("Qual é o seu nome completo? ")
print(f"Olá, {nome}! Resolva 2 * a * 3 * b, em que a vale 3 e b vale 5.")
resposta = int(input("Resposta: "))
if resposta == 2 * 3 * 3 * 5:
    print("Você acertou!")
else:
    print("Você errou.")

print("Próxima fase: você ganha R$ 750 e recebe um aumento de 15%.")
resposta = float(input("Quanto passa a ganhar? R$ "))
if resposta == 750 + 750 * 15 / 100:
    print("Você acertou mais uma, muito bem!")
else:
    print("Não foi dessa vez. Volte para o começo.")
