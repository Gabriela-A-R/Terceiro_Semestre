import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font

#Passo 1; criando o DataFreme e salvando o arquivo:
dados = {
    'produto': ['Caneta', 'Lapis', 'Caderno', 'Borracha'],
    "preço": [2.50, 1.20, 15.00, 0.90]
}

df = pd.DataFrame(dados)

#salva o arquivo (excel):
df.to_excel('produtos.xlsx', index=False, engine='openpyxl')

#Passo 2; reabrir o arquivo Excel com openpyxl e aplica a formatação:
wb = load_workbook('produtos.xlsx') #wb = workbook
ws = wb.active #seleciona a planilha

#Passo 3; Deixar a primeira linha em negrito:
for call in ws[1]:
    call.font = Font(bold=True)

wb.save('produtos_formatado.xlsx')
print('arquivo criado com sucesso!')
