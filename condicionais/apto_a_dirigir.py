idade = int(input("Quantos anos você tem? "))
cnh = input("Você tem CNH? (sim/não) ").strip().lower()
if idade >= 18 and cnh == "sim":
    print("Você está apto a dirigir.")
else:
    print("Você não pode dirigir.")
