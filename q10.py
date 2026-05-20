nota1 = float(input("Digite a 1º nota: "))
nota2 = float(input("Digite a 2º nota: "))

media = (nota1 + nota2) / 2
print(f"Sua média é: {media}")

if media >= 7:
    print ("Aprovado")

elif media >= 5 and media <= 6.9:
    print("Recuperação")

else:
    print("Reprovado")