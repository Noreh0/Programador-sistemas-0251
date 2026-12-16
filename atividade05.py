# Crie um algoritmo que exiba a Nota do aluno.

# Com as seguintes informações:
# aluno e nota

# E exiba uma mensagem como 
# Aluno: João - Nota: 8.5
alunos = int(input("Digite o total de alunos que fizeram a prova: "))
notas = []
if (alunos > 0):
    for i in range(alunos):
        aluno = input("Nome do aluno: ")
        nota = float(input("Digite a nota dele(a): "))
        notas.append(nota)
        print("Nota adicionada a média")
else:
    print("Necessário ter alunos")

media = sum(notas) / alunos
print(f"Média da turma: {media:.2f}")
