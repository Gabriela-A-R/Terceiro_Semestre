import requests
from bs4 import BeautifulSoup
import sqlite3

import sys
import io 
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


url = "https://books.toscrape.com/"
resp = requests.get(url)
soup = BeautifulSoup(resp.text, "html.parser")

livros = []

for livro in soup.find_all("article", class_="product_pod"):

    titulo = livro.h3.a["title"]
    preco = livro.find("p", class_="price_color").text.strip()
    if livro.find("p", class_="star-rating One"):
        avaliacao = "One"
    elif livro.find("p", class_="star-rating Two"):
        avaliacao = "Two"
    elif livro.find("p", class_="star-rating Three"):
        avaliacao = "Three"
    elif livro.find("p", class_="star-rating Four"):
        avaliacao = "Four"
    elif livro.find("p", class_="star-rating Five"):
        avaliacao = "Five"
    else:
        avaliacao = "null"
    disponibilidade = livro.find("p", class_="instock availability").text.strip()

    livros.append({
        "Titulo": titulo,
        "Preço": preco,
        "Avaliação": avaliacao,
        "Disponibilidade": disponibilidade
    })


conexao = sqlite3.connect("livraria.db")
cursor = conexao.cursor()

cursor.execute('''
                CREATE TABLE IF NOT EXISTS livros(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT,
                preco TEXT,
                avaliacao TEXT,
                disponibilidade TEXT
                )
               ''')

for livro in livros[:10]:
    cursor.execute('''
                    INSERT INTO livros(titulo, preco, avaliacao, disponibilidade)
                    VALUES(?,?,?,?)
                    ''',(livro["Titulo"], livro["Preço"], livro["Avaliação"], livro["Disponibilidade"]))
    conexao.commit()

print("Dados inseridos no Banco:")
cursor.execute("SELECT * FROM livros")
for linha in cursor.fetchall():
    print(linha)

conexao.close()
