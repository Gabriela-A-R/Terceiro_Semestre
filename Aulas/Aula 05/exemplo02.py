#trazer todo o conteudo de um site: 
import requests

# url = 'https://google.com'
# resposta = requests.get(url)

# print(resposta.text)

# fazer uma requisição para uma API REST:

'''url = 'https://api.agify.io/?name=Gabriela'
res = requests.get(url)

dados = res.json()
print(dados)'''

# envio de dados via POST:

'''url = 'https://httpbin.org/post'
dados = {'nome': 'Ana', 'idade': 25}
resposta = requests.post(url,data=dados)

print(resposta.json())'''

#Verificar o Status da pagina web:
url = 'https://google.com'
res = requests.get(url)

if res.status_code == 200:
    print('Site está online')
else:
    print('erro ao acessar o site')
