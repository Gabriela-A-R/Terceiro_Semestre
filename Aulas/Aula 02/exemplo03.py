# navegar e extrair os links e os titulos dos livros:
import requests
from bs4 import BeautifulSoup

import sys #pra alterar oa caracteres na forma portugues
import io 
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

base_url = "https://books.toscrape.com/catalogue/page-{}.html"
base_detalhes = "https://books.toscrape.com/catalogue/"

#visitar as 5 primei pag:
for pag in range(1,6):
    url = base_url.format(pag)
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, "html.parser")

    print(f'\n Pagina {pag}')

    livros = soup.find_all("h3")
    for livro in livros:
        link = livro.find("a")["href"]
        titulo = livro.find("a")["title"]

        #ajuste do link dos detalhes
        url_detalhes = base_detalhes + link
        print(f"Titulo: {titulo} Link: {url_detalhes} ")

