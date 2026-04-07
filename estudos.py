import os
os.system("cls")

horas = int(input("Quantidade de horas de estudo: "))

if horas < 2:
    print("Que feio, estudando pouco, melhore. ")
elif horas == 2:
    print("Estudo médio.")
elif horas == 4:
    print("Estudando muito bem, parabéns. ")
elif horas <= 9:
    print("Muito acima do esperado, parabéns. ")
elif horas >= 10:
    print("Você é louco.")