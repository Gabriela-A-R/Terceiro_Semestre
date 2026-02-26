import requests
#para deixar na formatação correta:
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

url = f"https://restcountries.com/v3.1/all"

resposta = requests.get(url)
dados = resposta.json()

#percorrer os paises e exibir nome e capital:
for pais in dados:
    nome = pais['name']['common']
    capital = pais.get('capital', ['Sem capital'])[0]
    print(f"Pais: {nome} - Capital: {capital}")
    