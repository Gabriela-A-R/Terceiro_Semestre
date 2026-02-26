#A série de Fibonacci é formada pela seqüência 1,1,2,3,5,8,13,21,34,55,...
#Faça um programa capaz de gerar a série até o n−ésimo termo.

# Fib = [0, 1]
# n = 5

# while len(Fib) < n:
#     f = Fib[-1] + Fib[-2]
#     Fib.append(f)
#     n += 1

# print(Fib)

n = int(input('Quantos termos quer mostrar: '))

termo1 = 0
termo2 = 1
print(f'{termo1}, {termo2}', end='')

cont = 3 # o proximo termo(o terceiro termo)

while cont <= n:
    termo3 = termo1 + termo2
    print(f', {termo3}', end='')

    termo1 = termo2
    termo2 = termo3
    cont +=1
print(', Fim')