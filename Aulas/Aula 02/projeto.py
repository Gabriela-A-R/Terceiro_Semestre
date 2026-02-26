
import requests
import pandas as pd
from bs4 import BeautifulSoup
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

import sys #pra alterar oa caracteres na forma portugues
import io 
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


#função para extrair dados de livros da pag web:
def extrairLivros(pagina):
    try:
        url = f"https://books.toscrape.com/catalogue/page-{pagina}.html"
        resp = requests.get(url)
        if resp.status_code != 200:
            return []
        soup = BeautifulSoup(resp.text, "html.parser")
        livros = []

        for artigo in soup.find_all("article", class_="product_pod"):
            titulo = artigo.h3.a["title"]
            preco = artigo.find("p", class_="price_color").text.strip()
            disponibilidade = artigo.find("p",class_="instock availability").text.strip()
            livros.append({
                "Titulo": titulo,
                "Preço": preco,
                "Disponibilidade": disponibilidade
            })
        return livros
    except Exception as e:
        print(f"Erro ao extrair livros da pagina {pagina}: {e}")
        return[]
    
print(extrairLivros(5))

#função para exportar para o excel

#função para exportar para PDF

#função para gerar o meno do usuario

#o codigo para executar o projeto o usuario digitar zero
