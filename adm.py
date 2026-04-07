import os
os.system("cls")

nome = input("Nome de usuário: ")
senha = int(input("Digite sua senha:"))
adm = 123

if nome == "GuiMo":
    if senha == adm:
        print("Acesso autorizado: ")
else:
    print("senha, ou usuário incorreto, acesso negado.")
