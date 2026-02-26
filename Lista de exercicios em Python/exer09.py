#Construa uma função que receba uma data no formato DD/MM/AAAA e
# devolva uma string no formato de “D de mesPorExtenso de AAAA”.
# Opcionalmente, valide a data e retorne NULL caso a data seja inválida.
    
meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
        'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
    
d, m, a = input('Digite a data: ').split('/')

dia = d
mes = int(m)
ano = a

for pos in range(1, len(meses)):
    if mes == pos:
        print(f'{dia} de {meses[pos]} de {ano}')
