import os
os.system("cls")

veiculo = (input("Digite o veículo usado: ")).lower()

if veiculo == "carro":
    print("Valor do pedágio é R$10,00")
elif veiculo == "moto":
    print("Valor do pedágio é R$5,00")
elif veiculo == "caminhão":
    print("Valor do pedágio é R$20,00")