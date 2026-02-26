# navegar entre varias pag e clotar o titulo dos livros:
import requests
from bs4 import BeautifulSoup

import sys #pra alterar oa caracteres na forma portugues
import io 
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

#visitar as 3 primei pag:
for pag in range(1,4):
    url = base_url.format(pag)
    print(f'\n Pagina {pag} - {url}')

    resposta = requests.get(url)
    soup = BeautifulSoup(resposta.text, "html.parser")

    livros = soup.find_all("h3")
    for livro in livros:
        titulo = livro.find("a")["title"]
        print("Titulo: ", titulo)

