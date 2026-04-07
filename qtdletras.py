import os
os.system("cls")

palavra = input("Uma palavra: ")
quantidade = [char for char in palavra if char.isalpha()]
total = len(quantidade)

print(f"Letras encontradas: {quantidade}")
print(f"Total de letras: {total}")