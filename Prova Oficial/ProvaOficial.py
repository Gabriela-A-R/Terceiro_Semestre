import requests, sqlite3, re, smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


url = "https://api.thecatapi.com/v1/breeds"
parametros = {
    "limit": 3
}

res = requests.get(url, params=parametros)
        
gatos = res.json()
dados = []

for gato in gatos:
    raca = gato["name"]
    temperamento = gato["temperament"]
    origem = gato["origin"]
    vidaUtil = gato["life_span"]
    sociavelCachorro = gato["dog_friendly"]
    sociavelCrianca = gato["child_friendly"]

    dados.append({
        'Raça': raca,
        'Temperamento': temperamento,
        'Origem': origem, 
        'Vida util': vidaUtil,
        'Sociável com Cachorros': sociavelCachorro,
        'Sociável com Crianças': sociavelCrianca
    })


conexao = sqlite3.connect("projeto_rpa.db")
cursor = conexao.cursor()

cursor.execute('''
                CREATE TABLE IF NOT EXISTS gatos(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               raça TEXT,
               temperamento TEXT,
               origem TEXT,
               vida_util NUMBER,
               sociavel_cachorro NUMBER,
               sociavel_criança NUMBER
               )
               ''')

for dado in dados:
    cursor.execute('''
               INSERT INTO gatos(raça, temperamento, origem, vida_util, sociavel_cachorro, sociavel_criança)
               VALUES(?,?,?,?,?,?)
               ''', (dado["Raça"], dado["Temperamento"], dado["Origem"], dado["Vida util"], dado["Sociável com Cachorros"], dado["Sociável com Crianças"]))
    conexao.commit()

cursor.execute('''
                CREATE TABLE IF NOT EXISTS dados_processados(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               soci_cachorro TEXT,
               soci_criança TEXT,
               expectativa_minima NUMBER,
               expectativa_maxima NUMBER
               )
               ''')

cursor.execute('''
               SELECT vida_util, sociavel_cachorro, sociavel_criança
               FROM gatos
               ''')
dados_processados = cursor.fetchall()

for vida, cachorro, crianca in dados_processados:
    soci_cachorro = "Sim" if cachorro > 3 else "Não"
    soci_crianca = "Sim" if crianca > 3 else "Não"

    anos = re.findall(r"\d+", vida or "")
    vida_min = int(anos[0]) if len(anos) > 0 else None
    vida_max = int(anos[1]) if len(anos) > 1 else None

    cursor.execute('''
                    INSERT INTO dados_processados(soci_cachorro, soci_criança, expectativa_minima, expectativa_maxima ) VALUES(?,?,?,?)
                    ''', (soci_cachorro, soci_crianca, vida_min, vida_max))
conexao.commit()

print("Dados inseridos no Banco:")
print("Tabela Gatos:")
cursor.execute("SELECT * FROM gatos")
for linha in cursor.fetchall():
    print(linha)
print("-="*50)
print("Tabela Dados Processados:")
cursor.execute("SELECT * FROM dados_processados")
for linha in cursor.fetchall():
    print(linha)

conexao.close()

remetente = "xxxxxxxxxxxxx@gmail.com"
senha = "123456"
destinatario = "xxxxx@email.com.br"

mensagem = MIMEMultipart()
mensagem['From'] = remetente
mensagem['To'] = destinatario
mensagem['Subject'] = "Dados coletados da API gatos"

corpo = "Nesse projeto, foi coletado as informações de: Raça, Temperamento, Origem, Vida Util, Se é sociavel com cachorros e crianças da API de gatos, e após passar esses dados para o banco de dados, realizei a o filtro e coletei informações mais especificas, e claras sobre a estatísticas de vida do gato e a socialidade em palavras não em numeros, anexei em uma tabela no mesmo banco de dados."
mensagem.attach(MIMEText(corpo, 'plain'))

try:
    servidor = smtplib.SMTP('smtp.gmail.com', 587)
    servidor.starttls()
    servidor.login(remetente, senha)
    servidor.sendmail(remetente, destinatario, mensagem.as_string())
    servidor.quit()
    print("-="*50)
    print("Email enviado com sucesso!")

except Exception as e:
    print("-="*50)
    print(f"Erro ao enviar email: {e}")
