# Numa eleição existem três candidatos. Faça um programa que peça o número total de eleitores. Peça para cada eleitor votar e ao final mostrar o número de votos de cada candidato.

candidato01 = 0
candidato02 = 0
candidato03 = 0
eleitores = int(input('Quantos eleitores? '))
votos = 1

while votos <= eleitores:
    numero = int(input(f'O eleitor {votos}, votará em: '))
    if numero == 1:
        candidato01 += 1
        votos += 1
    elif numero == 2:
        candidato02 += 1
        votos += 1
    elif numero == 3:
        candidato03 += 1
        votos += 1
    else:
        print('Numero invalido, digite novamente:')

print(f'O Candidato 01 teve: {candidato01}')
print(f'O Candidato 02 teve: {candidato02}')
print(f'O Candidato 03 teve: {candidato03}')
