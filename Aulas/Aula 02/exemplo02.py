#navegação altomatica ate acabar as paginas:
import requests
from bs4 import BeautifulSoup

import sys #pra alterar oa caracteres na forma portugues
import io 
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

pagina = 1
encontrou = True

while encontrou:
    url = f"https://books.toscrape.com/catalogue/page-{pagina}.html"
    res = requests.get(url)

    if res.status_code != 200:
        break #pagina inexistente, fim da navegação

    soup = BeautifulSoup(res.text, "html.parser")
    livros = soup.find_all("h3")

    if not livros:
        break #verifica se a lista tem conteudo

    print(f"\n Pagina: {pagina}")
    for livro in livros:
        titulo = livro.find("a")["title"]
        print("Livro: ", titulo)

    pagina += 1
