peso = float (input("Informe seu peso: "))
altura = float (input("Informe sua altura: "))

imc = peso / altura**2

print(f"Seu IMC é: {imc}")

if imc < 18.5 :
    print("Abaixo do peso")

if imc > 18.5 and imc < 24.9:
    print("Peso Normal")

if imc > 24.9:
    print("Sobrepeso")
