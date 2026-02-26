import requests
import pandas as pd
from bs4 import BeautifulSoup
from openpyxl import load_workbook
from openpyxl.styles import Font

def extrair_dados(url_base, url_pagina):
    resposta = requests.get(url_base + url_pagina)
    soup = BeautifulSoup(resposta.text, 'html.parser')

    livros = soup.find_all('article', class_='product_pod')

    dados = []
    for livro in livros:
        titulo = livro.h3.a['title']
        preco = livro.find('p', class_='price_color').text
        disponibilidade = livro.find('p', class_='instock availability').text
        link = url_base + livro.h3.a['href']

        dados.append({
            'Titulo': titulo,
            'Preço': preco,
            'disponibilidade': disponibilidade,
            'Link': link
        })
    return dados

#1 URL base
url_base ='https://books.toscrape.com/'
todos_os_livros = []

for pag in range(1, 4):
    if pag == 1:
        url_pagina = 'index.html'
    else:
        url_pagina = f'catalogue/page-{pag}.html'
        livros_pagina = extrair_dados(url_base, url_pagina)
        todos_os_livros.extend(livros_pagina)

#cria um datafreme:
df = pd.DataFrame(todos_os_livros)

# salvar em excel:
df.to_excel('Relatorio_dos_livros.xlsx', index=False, engine='openpyxl')
print('arquivo criado com sucesso!')
