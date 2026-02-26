# Faça um Programa que pergunte quanto você ganha por hora e o número
# de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês, sabendo-se que são descontados 11% para o Imposto de
# Renda, 8% para o INSS e 5% para o sindicato, faça um programa que nos
# dê:

# a. salário bruto.
# b. quanto pagou ao INSS.
# c. quanto pagou ao sindicato.
# d. o salário líquido.
# e. calcule os descontos e o salário líquido, conforme a tabela abaixo:

# + Salário Bruto: R$
# - IR (11%): R$
# - INSS (8%): R$
# - Sindicato (5%): R$
# = Salário Líquido: R$

porHora = float(input('Quanto ganha por hora: '))
horas = int(input('Quantas horas trabalha no mês: '))

bruto = horas * porHora
ir = bruto * 0.11
inss = bruto * 0.08
sind = bruto * 0.05
liquido = bruto - ir - inss - sind

print(f'+ Salário Bruto: R$ {bruto}')
print(f'- IR (11%): R$ {ir}')
print(f'- INSS (8%): R$ {inss}')
print(f'- Sindicato (5%): R$ {sind}')
print(f'= Salário Líquido: R$ {liquido}')
