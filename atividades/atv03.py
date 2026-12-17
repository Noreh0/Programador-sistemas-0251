# Criar $produto, $preco e $quantidade
# calcular o total da compra com o operador de multiplicação
# imprimir o resultado formatado (ex.:
# “Nome do Produto: Fone de Ouvido” 
# "Total da compra: R$ 150"
# ).
produto = input('Digite o nome do produto: ')
preco = float(input("Digite o valor do produto: "))
quant = int(input("Digite a quantidade do produto: "))

print(f"Nome do Produto: {produto}") 
print(f"Total da compra: R${quant * preco:.2f}")