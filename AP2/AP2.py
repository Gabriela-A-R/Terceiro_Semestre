from bs4 import BeautifulSoup
from deep_translator import GoogleTranslator
from datetime import datetime
from docx import Document
import requests, sqlite3, sys, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def coletar_paises():
    pais_pt = []
    for paises in range(3):
        pais = input(f"Digite o {paises+1}º país: ")
        pais_pt.append(pais)
    print(f"Países digitados: {pais_pt}")
    return pais_pt


def traduzir_paises(lista_pt):
    tradutor = GoogleTranslator(source='pt', target='en')
    paises_traduzido = []
    for pais in lista_pt:
        pais_traduzido = tradutor.translate(pais)
        paises_traduzido.append(pais_traduzido)
    return paises_traduzido


def info_pais(pais_en):

    dados_coletados = []

    for pais in pais_en:
        url = f'https://restcountries.com/v3.1/name/{pais}'
        resposta = requests.get(url)

        if resposta.status_code == 200:
            dados = resposta.json()
            info = dados[0]

            print('====================')

            nome_comum = info['name'].get('common', 'Desconhecido')
            print(f'Nome comum: {nome_comum}')

            nome_oficial = info['name'].get('official', 'Desconhecido')
            print(f'Nome oficial: {nome_oficial}')

            capital = info.get('capital', ['Desconhecida'])[0]
            print(f'Capital: {capital}')

            continente = info.get('continents', ['Desconhecido'])[0]
            print(f'Continente: {continente}')

            regiao = info.get('region', 'Desconhecida')
            print(f'Região: {regiao}')
            
            sub_regiao = info.get('subregion', 'Desconhecida')
            print(f'Sub-região: {sub_regiao}')

            populacao = info.get('population', 0)
            print(f'População: {populacao}')

            area = info.get('area', 0.0)
            print(f'Área total: {area} km²')
        
            moedas = info.get('currencies')
            if moedas:
                for dados_moeda in moedas.values():
                    moeda_nome = dados_moeda.get('name', 'Desconhecida')
                    moeda_simbolo = dados_moeda.get('symbol', 'N/A')
                    print(f'Moeda: {moeda_nome} ({moeda_simbolo})')
                    break

            idiomas = info.get('languages')
            if idiomas:
                for nome_idioma in idiomas.values():
                    print(f'Idioma principal: {nome_idioma}')
                    break
            else:
                print('Idioma principal: Informação não disponível')

            fusos = info.get('timezones', ['Sem fuso'])
            for fuso in fusos:
                print(f'Fusos horários: {fuso}')

            bandeiras = info.get('flags')
            if bandeiras:
                url_bandeira = bandeiras.get('png', 'Sem URL')
                print(f'URL da bandeira: {url_bandeira}')
            else:
                print('URL da bandeira: Informação não disponível')

            print('====================')

            conexao_bd(
                nome_comum, nome_oficial, capital, continente, regiao,
                sub_regiao, populacao, area, moeda_nome, moeda_simbolo,
                nome_idioma, url_bandeira
            )

            dados_coletados.append({
                'nome_comum': nome_comum,
                'nome_oficial': nome_oficial,
                'capital': capital,
                'continente': continente,
                'regiao': regiao,
                'sub_regiao': sub_regiao,
                'populacao': populacao,
                'area': area,
                'moeda_nome': moeda_nome,
                'moeda_simbolo': moeda_simbolo,
                'idioma_principal': nome_idioma,
                'fusos': fusos,
                'url_bandeira': url_bandeira
            })
            
        else:
            print("País não encontrado ou erro na requisição.")

    return dados_coletados

def conexao_bd(nome_comum, nome_oficial, capital, continente, regiao, sub_regiao, populacao, area, moeda_nome, moeda_simbolo, idioma_principal, url_bandeira):
    conexao = sqlite3.connect('paises.db')
    cursor = conexao.cursor()
    cursor.execute('''
                    CREATE TABLE IF NOT EXISTS paises(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nome_comum TEXT,
                        nome_oficial TEXT,
                        capital TEXT,
                        continente TEXT,
                        regiao TEXT,
                        sub_regiao TEXT,
                        populacao INTEGER,
                        area REAL,
                        moeda_nome TEXT,
                        moeda_simbolo TEXT,
                        idioma_principal TEXT,
                        url_bandeira TEXT
                    )
                   ''')
    
    cursor.execute('''
        INSERT INTO paises (nome_comum, nome_oficial, capital, continente, regiao, sub_regiao, populacao, area, moeda_nome, moeda_simbolo, idioma_principal, url_bandeira)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (nome_comum, nome_oficial, capital, continente, regiao, sub_regiao, populacao, area, moeda_nome, moeda_simbolo, idioma_principal, url_bandeira))
    
    conexao.commit()

    print('\nDados inseridos no Banco:')
    cursor.execute('SELECT * FROM paises')
    for linha in cursor.fetchall():
        print(linha)
    
    conexao.close()

def main():
    pais_pt = coletar_paises()
    pais_en = traduzir_paises(pais_pt)
    dados = info_pais(pais_en)

if __name__ == "__main__":
    main()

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


hoje = datetime.now().strftime("%d/%m/%Y")

conexao_livraria = sqlite3.connect("livraria.db")
cursor_livraria = conexao_livraria.cursor()
cursor_livraria.execute("SELECT titulo, preco, avaliacao, disponibilidade FROM livros")
livros = cursor_livraria.fetchall()

conexao_paises = sqlite3.connect("paises.db")
cursor_paises = conexao_paises.cursor()
cursor_paises.execute("SELECT nome_comum, nome_oficial, capital, continente, regiao, sub_regiao, populacao, area, moeda_nome, moeda_simbolo, idioma_principal, url_bandeira FROM paises")
paises = cursor_paises.fetchall()

documento = Document()

documento.add_heading('Informações:', level=1)
documento.add_paragraph(f'Alunos: Gabriela Araujo Rodrigues_RA: 2400644 e Victor Alexandre Matuzzo de Jesus_RA: 2400690')
documento.add_paragraph(f"Data de geração do relatório: {hoje}")

documento.add_heading('Relatório de Paises:', level=1)

for pais in paises:
    documento.add_paragraph(f'Pais: {pais[0]}')
    tabela_paises = documento.add_table(rows=0, cols=2)
    tabela_paises.style = 'Table Grid'

    dados_tabela = {
        "Nome Comum": pais[0],
        "Nome Oficial": pais[1],
        "Capital": pais[2],
        "Continente": pais[3],
        "Região":pais[4],
        "Sub região":pais[5],
        "População": str(pais[6]),
        "Área":str(pais[7]),
        "Nome da moeda":pais[8],
        "Simbolo da moeda": pais[9],
        "Idioma Principal":pais[10],
        "Url da bandeira":pais[11]
    }

    for chave, valor in dados_tabela.items():
        linha = tabela_paises.add_row().cells
        linha[0].text = chave
        linha[1].text = valor

    documento.add_paragraph()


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
conexao_paises.close
