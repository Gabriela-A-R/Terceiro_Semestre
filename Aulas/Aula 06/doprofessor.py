#0 - Importação da bibliotecas usadas
import requests
import sqlite3 
#Correção dos caracteres
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

#1 - Coleta de dados da API
pais = "brazil"
url = f"https://restcountries.com/v3.1/name/{pais}"
resposta = requests.get(url)
dados = resposta.json()

info = dados[0]
nome = info['name']['common']
capital = info['capital'][0] if 'capital' in info else 'N/A'
regiao = info['region']
populacao = info['population']

print("Dados extraidos da API:")
print(f"Nome: {nome}")
print(f"Capital: {capital}")
print(f"Região: {regiao}")
print(f"População: {populacao}")

#2 - Criar e conectar com BD
conexao = sqlite3.connect("paises.db")
cursor = conexao.cursor()
#2.1 - Criação da Tabela (somente se ela não existir)
cursor.execute('''
               CREATE TABLE IF NOT EXISTS paises(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nome TEXT,
                   capital TEXT,
                   regiao TEXT,
                   populacao INTEGER
               )
               ''')

#3 - Inserir as informações Coletadas
cursor.execute('''
               INSERT INTO paises(nome, capital, regiao, populacao)
               VALUES(?,?,?,?)
               ''',(nome, capital, regiao, populacao))
conexao.commit()

#4 - Consultar as informações inseridas
print("\nDados inseridos no Banco:")
cursor.execute("SELECT * FROM paises")
for linha in cursor.fetchall():
    print(linha)

#Fecho conexão
conexao.close()