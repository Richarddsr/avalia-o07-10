""" (2.0 pontos) Desenvolva um programa que permita cadastrar as notas de alunos
em uma disciplina. - Ler o nome e a nota de cada aluno. - Armazenar somente as
notas em uma lista. - O cadastro deve ser encerrado quando for digitada uma nota
negativa.
Ao final, o programa deve calcular e exibir:
Universidade Federal de Santa Catarina
● A quantidade total de alunos cadastrados.
● A maior nota registrada.
● A menor nota registrada.
● A média geral da turma.
Exemplo de interação:
Digite o nome do aluno: Ana
Digite a nota: 8.5
Digite o nome do aluno: Lucas
Digite a nota: 6.0
Digite o nome do aluno: Marina
Digite a nota: 9.2
Digite o nome do aluno: Fim
Digite a nota: -1
Quantidade de alunos: 3
Maior nota: 9.2
Menor nota: 6.0
Média da turma: 7.90 .
Obs.: Utilizar listas e análise de dados.
 """

notas = []
while True:
    nome = input("Digite o nome do aluno: ")
    nota = float(input("Digite a nota: "))
    if nota < 0:
        break
    notas.append(nota)
quantidade_alunos = len(notas)
if quantidade_alunos > 0:
    maior_nota = max(notas)
    menor_nota = min(notas)
    media_turma = sum(notas) / quantidade_alunos
    print("\nUniversidade Federal de Santa Catarina")
    print(f"Quantidade de alunos: {quantidade_alunos}")
    print(f"Maior nota: {maior_nota}")
    print(f"Menor nota: {menor_nota}")
    print(f"Média da turma: {media_turma:.2f}")