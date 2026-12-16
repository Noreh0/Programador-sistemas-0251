# STRING

nome_usuario = "Heron"
# nome_usuario o nome da variável
# "Heron" o valor da variável
nome_02 = str("Darion")
# str == string
email = "heronricardo70@gamil.com"


# INT
idade = 23
idade_02 = int(48)

# FLOAT

preco = 5.99
preco_02 = float(10.99)

# BOOLEAN

maior_idade = False
menor_idade = True

# ARRAY - LISTA

compras = ["Banana", "Melancia", "Abacaxi", "Arroz", "Aborba"]
valores = [10, 4.5, 7.98, 12, -55, -4.8]

#TUPLA

valores_fixos = ("Heron", 23)
idades_fixas = (17, 23, 18, 42, 59)

#DICIONARIOS

ficha_usuario = {"nome": "Heron", "idade": 23, "ativo": True}
#                 chave : valor, chave : valor, chave : valor 
print(ficha_usuario["nome"])

# FUNÇÕES

def helloworld(nome):
    # virgula do python é a mesma coisa do ponto do php na impressão
    print("Olá", nome, "seja bem-vindo!")
    print(f"Olá {nome} seja bem-vindo!")

helloworld(nome_usuario)

def helloworld_2():
    # virgula do python é a mesma coisa do ponto do php na impressão
    print("Olá seja bem-vindo!")

helloworld_2()

# CLASSE -> Utilizado em POO

class Usuario():
    def __init__(self, nome, idade, email):
        self.nome = nome
        self.idade = idade
        self.email = email
    def __str__(self):
        return f"Olá meu nome é {self.nome}, tenho {self.idade} anos de idade e meu e-mail é o: {self.email}!"

usuario01 = Usuario("Heron", 23, "heron@gmail.com")

print(usuario01)