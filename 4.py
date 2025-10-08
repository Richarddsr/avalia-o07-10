""" (3.0 pontos) Crie um programa para analisar vendas de produtos.
O programa deve ter uma função chamada analisar_vendas que receba uma lista
com os valores de vendas.
A função deve retornar:
● O total de vendedores.
● O valor da maior venda.
● O valor da menor venda.
● A quantidade de vendedores com vendas acima de R$ 5.000,00.
● A média de vendas. O programa deve:
● Ler os valores de vendas até o usuário digitar -1.
● Chamar a função e exibir os resultados.
Exemplo de interação:
Digite o valor da venda: 3200
Digite o valor da venda: 7500
Digite o valor da venda: 1800
Digite o valor da venda: 5600
Digite o valor da venda: -1
Resultados:
Total de vendedores: 4
Maior venda: R$ 7500.00
Menor venda: R$ 1800.00
Quantidade de vendedores com venda acima de R$ 5000: 2
Média de vendas: R$ 4525.00. """

def analisar_vendas(vendas):
    total_vendedores = len(vendas)
    maior_venda = max(vendas) if vendas else 0
    menor_venda = min(vendas) if vendas else 0
    acima_de_5000 = sum(1 for venda in vendas if venda > 5000)
    media_vendas = sum(vendas) / total_vendedores if total_vendedores > 0 else 0
    return total_vendedores, maior_venda, menor_venda, acima_de_5000, media_vendas
vendas = []
while True:
    valor = float(input("Digite o valor da venda: "))
    if valor == -1:
        break
    vendas.append(valor)
resultados = analisar_vendas(vendas)
print("Resultados:")
print(f"Total de vendedores: {resultados[0]}")
print(f"Maior venda: R$ {resultados[1]:.2f}")
print(f"Menor venda: R$ {resultados[2]:.2f}")
print(f"Quantidade de vendedores com venda acima de R$ 5000: {resultados[3]}")
print(f"Média de vendas: R$ {resultados[4]:.2f}")
