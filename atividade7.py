while True:
    nota1 = int(input("Digite sua primeira nota:\n| "))
    nota2 = int(input("Digite sua segunda nota:\n| "))
    media = (nota1 + nota2) / 2
    if  media >= 6 and media <= 10:
        print(f"Você foi aprovado com a nota {media:.1f}")
        break
    elif media < 6 and media >=0:
        print(f"Você foi reprovado com a nota {media:.1f}")
        break
    else:
        print("Nota inválida")

