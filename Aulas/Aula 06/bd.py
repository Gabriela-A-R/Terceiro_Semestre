#Importação da bibliotecas usadas:
import requests
import sqlite3

#Correção dos caracteres:
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# coleta de dados da API:
pais ="japan"
url = f"https://restcountries.com/v3.1/name/{pais}"
resposta = requests.get(url)
dados = resposta.json()

info = dados[0]
nome = info['name']['common']
capital = info['capital'][0] if 'capital' in info else 'Não existe'
regiao = info['region']
populacao = info['population']

print("Dados estraidos da API:")
print(f'Nome: {nome}')
print(f"Capital: {capital}")
print(f"Região {regiao}")
print(f"População: {populacao}")

#Criar e conectar com BD:
conexao = sqlite3.connect("paises.db")
cursor = conexao.cursor()

#Cria tabela se não exite:
cursor.execute('''
                CREATE TABLE IF NOT EXISTS paises(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                capital TEXT,
                regiao TEXT,
                populacao INTEGER
               )
               ''')

#Inserir as informações Coletadas:
cursor.execute('''
               INSERT INTO paises(nome, capital, regiao, populacao)
               VALUES(?,?,?,?)
               ''',(nome, capital, regiao, populacao))
conexao.commit()

#Consultar as informações inseridas:
print("Dados inseridos no Banco:")
cursor.execute("SELECT * FROM paises")
for linha in cursor.fetchall():
    print(linha)

#Fechar a conexão:
conexao.close()
