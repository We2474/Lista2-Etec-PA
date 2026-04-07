import os
os.system("cls")

cor = input("Digite a cor so semáforo no momento: ").lower()

if cor == "verde":
    print("Pode passar.")
elif cor == "amarelo":
    print("Cuidado. ")
elif cor == "vermelho":
    print("Pare. ")
else:
    print("cor inválida.")

