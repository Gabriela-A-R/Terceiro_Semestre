# Contador de Vogais: Peça ao usuário para digitar uma frase e conte o
# número de vogais (a, e, i, o, u) na frase.

frase = input('A frase a contar as vogais: ')
vogais = 0

for palavra in frase:
    for letra in palavra:
        if letra in 'AaEeIiOoUu':
            vogais += 1
        
print(f'Nessa frase temos {vogais} vogais.')

