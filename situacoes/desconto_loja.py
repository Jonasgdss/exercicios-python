preco = float(input("Qual é o preço da camisa? R$ "))
porcentagem = float(input("Qual é o desconto (%)? "))
desconto = preco * porcentagem / 100
final = preco - desconto
print(f"Valor do desconto: R$ {desconto:.2f}")
print(f"A camisa sai por R$ {final:.2f}")
