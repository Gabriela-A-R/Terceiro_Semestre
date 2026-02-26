#Faça um Programa que peça a temperatura em graus Fahrenheit, transforme e mostre a temperatura em graus Celsius.

fah = float(input('Temperatura em Fahrenheit: '))
cel = (fah - 32)* 5/9
print(f'{fah}º F é {cel:.3}º C')