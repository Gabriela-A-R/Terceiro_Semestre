from bs4 import BeautifulSoup

html = '''
    <html>
        <body>
            <h1>Olá Mundo!</h1>
            <p class="msg">Bem vindo ao Web Scraping!</p>
            <p>Outro texto</p>
        </body>
    </html>
'''

soup = BeautifulSoup(html,'html.parser')
print(soup.h1.text)
print(soup.find('p').text) #para na primeira ocorrencia 

todos = soup.find_all('p') #pega todos os p e coloca numa lista
print(todos)