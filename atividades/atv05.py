idade = int(input("Digite a sua idade: "))
altura = float(input("Digite sua altura: "))
peso = float(input("Digite seu peso: "))

imc = peso / (altura ** 2) # peso / (altura * altura)
print("Seu IMC é:", round(imc, 2))