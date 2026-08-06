valor = int(input("Digite o valor do saque:\n| "))

notas50 = valor // 50
resto = valor % 50

notas20 = resto // 20
resto = resto % 20

notas10 = resto // 10

print("Notas de R$50: ", notas50)
print("Notas de R$20: ", notas20)
print("Notas de R$10: ", notas10)