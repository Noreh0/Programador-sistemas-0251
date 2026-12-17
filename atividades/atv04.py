preco = float(input("Digite o valor do produto: "))
desconto = float(input("Digite o valor do desconto: "))

desconto_calc = preco * (desconto / 100)
print(f"Desconto da compra: R${desconto_calc:.2f}")
print(f"Valor da compra: R${(preco-desconto_calc):.2f}")