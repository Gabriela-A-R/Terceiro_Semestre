#automação de planilhas
'''
CRIAÇÃO:

1. criar um dataframe com os dados:
2. calcular a media e criar uma nova coluna no dataframe(usando o pandas)
3. Salvar em excel:
4. Abrindo o arquivo para formatar:
5. formatar o cabeçalho da planilha:
6. formatar os dados numericos com 2 casas decimais
7. verificando as notas < 7, e colocando fundo
8. Salvar as alterações:
'''

#Bibliotecas utilizadas:
'''
Pandas
Openpyxl '''

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

# 1. criar um dataframe com os dados:
dados = {
    'Nome': ['Ana', 'Bruna', 'Carla', 'Diana'],
    'Nota 1': [8.5, 7.0, 6.0, 9.0],
    'Nota 2': [9.0, 6.5, 7.5, 8.0]
}
df = pd.DataFrame(dados)


#2. calcular a media e criar uma nova coluna no dataframe(usando o pandas):
df['Media'] = df[['Nota 1', 'Nota 2']].mean(axis=1) #mean(axis=1), serve pra fazer a media


#3. Salvar em excel:
arquivo_excel = 'notas.xlsx'
df.to_excel(arquivo_excel, index=False, sheet_name='Notas')

#4. Abrindo o arquivo para formatar:
wb = load_workbook(arquivo_excel)
ws = wb['Notas']

#5. formatar o cabeçalho da planilha:
header_fill = PatternFill(start_color="DDDDDD", fill_type="solid")
for celula in ws[1]:
    celula.font = Font(bold=True)
    celula.fill = header_fill

#6. formatar os dados numericos com 2 casas decimais:
for linha in ws.iter_rows(min_row=2, min_col=2, max_col=4):
    for celula in linha:
        celula.number_format = '0.00'

#7. verificando as notas < 7, e colocando fundo:
for linha in ws.iter_rows(min_row=2, min_col=2, max_col=4):
    for celula in linha:
        if isinstance(celula.value, (int, float)) and celula.value < 7:
            celula.fill = PatternFill(start_color="FFCCCC", fill_type="solid")

#8. Salvar as alterações:
wb.save(arquivo_excel)

print(f"A planilha '{arquivo_excel}' foi criada e formatada com sucesso!")

