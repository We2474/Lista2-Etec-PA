import os
os.system("cls")

num = int(input("Digite um número de 1 a 50, ou diferente disso:"))

if num > 50:
    print("Fora do intervalo numérico.")
elif num < 1:
    print("Fora do intervalo numérico.")
else:
    print("Está entre 1 e 50.")