import os
os.system("cls")

v = int(input("Digite a velocidade que está andando: "))

if v <= 80:
    print("Tá tranquilo, sem multas. ")
else:
    print("Seu fora da lei, vai tomar multa, safado. ")