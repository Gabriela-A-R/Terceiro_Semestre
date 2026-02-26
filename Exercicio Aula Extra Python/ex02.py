#Função de cálculo do máximo de uma lista

#Nomes = ['Ana', 'beatriz', 'Camila', 'Daniela', 'Eliana', 'Fabiana', 'Gabriela', 'Helena', 'Ivone', 'Joana']
Numeros = [20, 49, 37, 45, 1, 8, 23, 41, 90, 72]

def maiorNum(Numeros):
    maximo = Numeros[0]
    for n in Numeros:
        if n > maximo:
            maximo = n
    return maximo
print(f'O maior numero é {maiorNum(Numeros)}')