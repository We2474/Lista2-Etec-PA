import os
os.system("cls")

ano = int(input("Digite um ano: "))

if ano % 4 == 0:
    print("ano bissexto. ")
else:
    print("Não é bissexto. ")