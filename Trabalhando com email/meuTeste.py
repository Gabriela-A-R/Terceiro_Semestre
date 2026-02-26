import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


remetente = "xxxx@gmail.com"
senha = "123456"

destinatario = "xxx@email.com.br"

mensagem = MIMEMultipart()
mensagem['From'] = remetente
mensagem['To'] = destinatario
mensagem['Subject'] = "Testando o Automatico hihi"

corpo = "Opa se tudo deu certo esse email foi escrito e enviado por mim, o filho da Gabriela, o queridinho, o imbativel: BOT, hahahaha"
mensagem.attach(MIMEText(corpo, 'plain'))

try:
    servidor = smtplib.SMTP('smtp.gmail.com', 587)
    servidor.starttls()
    servidor.login(remetente, senha)
    servidor.sendmail(remetente, destinatario, mensagem.as_string())
    servidor.quit()
    print("Email enviado com sucesso!")

except Exception as e:
    print(f"Erro ao enviar email: {e}")