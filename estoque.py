import os
os.system("cls")

estoque = int(input("Quantidade de produtos: "))

if estoque < 5:
    print("Estoque baixo. ")
else:
    print("Estoque OK! ")