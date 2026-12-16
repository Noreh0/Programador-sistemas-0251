# Criar um algorítimo para verificar se aluno foi aprovado em nossa matéria, para isso ele precisa ter uma média superior a 7.0:
# Este aluno recebeu as seguintes notas no ano:
# Prova I: 7.3
# Prova II: 4.9
# Prova III: 6.8
# Prova IV: 3.7
# No terminal:
# print(aprovado)

media = (7.3 + 4.9 + 6.8 + 3.7) / 4
print(f"Media doa aluno: {media:.2f}")

print("Aprovação:", media > 7.0)