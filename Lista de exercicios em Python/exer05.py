# Faça um programa que peça 10 números inteiros, calcule e mostre a quantidade de números pares e a quantidade de números ímpares.

n = 0
impar = 0
par = 0

while n < 10:
    num = int(input('Digite um numero: '))
    if num % 2 == 0:
        par += 1
    else:
        impar += 1
    n += 1
print(f'Dos 10 numeros, {impar} são impares')
print(f'Dos 10 numeros, {par} são pares')
