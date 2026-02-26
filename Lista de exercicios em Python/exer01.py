# Crie um programa que determine se um ano é bissexto com base nas
# regras do calendário gregoriano. Seu programa deve receber um ano como
# entrada e verificar se ele atende às seguintes condições:
# -> Um ano é bissexto se for divisível por 4, exceto se também for divisível por 100.
# -> Entretanto, se o ano for divisível por 100 e por 400, ele será bissexto.
# Com base nessas regras, implemente a lógica e exiba se o ano fornecido é bissexto ou não.

ano = int(input('Digite o ano à verificar:'))

if ano % 4 == 0:
    if ano % 100 == 0 and ano % 400 == 0:
        print(f'{ano} é um ano bissexto')
    elif ano % 100 == 0:
        print(f'{ano} não é um ano bissexto')
    else:
        print(f'{ano} é um ano bissexto')
else:
    print(f'{ano} não é um ano bissexto')
    
