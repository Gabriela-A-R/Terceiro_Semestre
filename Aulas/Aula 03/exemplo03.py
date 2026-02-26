import pandas as pd
#instalar a biblioteca openpyxl(pip intall openpyxl):
from openpyxl import Workbook, load_workbook
from openpyxl.styles import PatternFill, Font

#Manipulação de arquivos(CSV e Excel):

#Criando arquivos:

#criar um DataFrame:
livros = [
    {"Titulo": "Jogos de herança", "Autor": "Jennifer Lynn", "Ano": 2020},
    {"Titulo": "O herdeiro perdido", "Autor": "Jennifer Lynn", "Ano": 2021},
    {"Titulo": "A aposta fianl", "Autor": "Jennifer Lynn", "Ano": 2022}
]
df = pd.DataFrame(livros)
print("DataFrame criado:")
print(df)

#exporta para CSV:
df.to_csv("livros.csv", index=False)#index falso pq não temos chaves a declarar 
print("arquivo criado com sucesso!!")

#exportar para Excel:
df.to_excel("livros.xlsx", index=False)
print("arquivo Excel criado com sucesso!!")

df_novo = pd.read_excel("livros.xlsx")#ler e 
df_novo["Ano"] = df_novo["Ano"] + 1
df_novo.to_excel("livros_atualizados.xlsx", index=False)
print("Aquivo atualizado e criado!!")

#formatar o arquivo excel
wb = load_workbook("livros_atualizados.xlsx")
ws = wb.active

#estilo para os titulos:
header_fill = PatternFill(start_color="FFC000",end_color="FFC000",fill_type="solid" )
header_font = Font(color="FFFFFF", bold=True)
for cell in ws[1]:
    cell.fill = header_fill
    cell.font = header_font

wb.save("livros_formatado.xlsx")
print("Planilha livros_formatado salva com sucesso!!")

