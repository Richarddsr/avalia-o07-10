""" (2.0 pontos) Crie um programa que possua uma função chamada avaliar_idade
que receba dois parâmetros: nome (texto) e idade (inteiro). A função deve retornar
uma mensagem conforme as faixas de idade: - Até 12 anos: "nome é uma
criança." - De 13 a 17 anos: "nome é um adolescente." - De 18 a 59 anos: "nome é
um adulto." - 60 anos ou mais: "nome é um idoso." No programa principal, solicite
o nome e idade de várias pessoas e mostre a avaliação. O programa deve
continuar até o usuário informar 'fim' como nome.
Exemplo de interação:
Nome: Ana
Idade: 10
Resultado: Ana é uma criança.
Nome: Lucas
Idade: 65
Resultado: Lucas é um idoso.
Nome: fim
Programa encerrado.
Obs.: Utilizar função e estruturas de decisão. """

def avaliar_idade(nome, idade):
    if idade <= 12:
        return f"{nome} é uma criança."
    elif 13 <= idade <= 17:
        return f"{nome} é um adolescente."
    elif 18 <= idade <= 59:
        return f"{nome} é um adulto."
    else:
        return f"{nome} é um idoso."
while True:
    nome = input("Nome: ")
    if nome.lower() == 'fim':
        print("Programa encerrado.")
        break
    idade = int(input("Idade: "))
    resultado = avaliar_idade(nome, idade)
    print("Resultado:", resultado)
    