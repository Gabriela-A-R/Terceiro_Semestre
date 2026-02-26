import requests
#para deixar na formatação correta:
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

pais ="brazil"
url = f"https://restcountries.com/v3.1/name/{pais}"

resposta = requests.get(url)
dados = resposta.json()

#exibir algumas informações:
info = dados[0]
print(f"Nome: {info['name']['common']}")
print(f"capital: {info['capital'][0]}")
print(f"Região: {info['region']}")
print(f"População: {info['population']}")

