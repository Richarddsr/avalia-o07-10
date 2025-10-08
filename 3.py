""" (3.0 pontos) Crie um programa que leia os tempos (em minutos) que 10 atletas
levaram para completar uma prova.
● Armazenar os tempos em uma lista.
● Calcular e mostrar:
● O melhor tempo (menor valor).
● O pior tempo (maior valor).
● A média dos tempos.
Exemplo de interação:
Universidade Federal de Santa Catarina
Digite o tempo do atleta 1: 12.5
Digite o tempo do atleta 2: 13.2 ...
Digite o tempo do atleta 10: 11.8
Melhor tempo: 11.8 minutos
Pior tempo: 14.7 minutos
Tempo médio: 12.94 minutos.
Obs.: Utilizar listas e cálculo de estatísticas. """

tempos = []
for i in range(1, 11):
    tempo = float(input(f"Digite o tempo do atleta {i}: "))
    tempos.append(tempo)
melhor_tempo = min(tempos)
pior_tempo = max(tempos)
media_tempos = sum(tempos) / len(tempos)
print("\nUniversidade Federal de Santa Catarina")
print(f"Melhor tempo: {melhor_tempo} minutos")
print(f"Pior tempo: {pior_tempo} minutos")
print(f"Tempo médio: {media_tempos:.2f} minutos")
