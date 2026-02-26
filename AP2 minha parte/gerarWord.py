from docx import Document
from datetime import datetime
import sqlite3

hoje = datetime.now().strftime("%d/%m/%Y")

#conectando ao Banco de dados livraria:
conexao_livraria = sqlite3.connect("livraria.db")
cursor_livraria = conexao_livraria.cursor()
cursor_livraria.execute("SELECT titulo, preco, avaliacao, disponibilidade FROM livros")
livros = cursor_livraria.fetchall()

#criando documento:
documento = Document()

#add cabeçario: 
documento.add_heading('Informações:', level=1)
documento.add_paragraph(f'Alunos: Gabriela Araujo Rodrigues_RA: 2400644 e Victor Alexandre Matuzzo de Jesus_RA: 2400690')
documento.add_paragraph(f"Data de geração do relatório: {hoje}")


documento.add_heading('Relatório de Paises:', level=1)
documento.add_paragraph('')

#relatorio Livros:
documento.add_heading('Relatório dos livros:', level=1)
tabela_livraria = documento.add_table(rows=1, cols=4)
tabela_livraria.style = 'Table Grid'

nome_coluna = tabela_livraria.rows[0].cells

nome_coluna[0].text = "Titulo"
nome_coluna[1].text = "Preço"
nome_coluna[2].text = "Avaliação"
nome_coluna[3].text = "Disponibilidade"

for titulo, preco, avaliacao, disponibilidade in livros:
    linha_coluna = tabela_livraria.add_row().cells

    linha_coluna[0].text = titulo
    linha_coluna[1].text = preco
    linha_coluna[2].text = avaliacao
    linha_coluna[3].text = disponibilidade





documento.save("Relatorio.docx")
print("Relatorio realizado com sucesso !!")

conexao_livraria.close

