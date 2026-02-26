from reportlab.pdfgen import canvas

#Passo 1; criar um arquivo pdf:
pdf = canvas.Canvas("exemplo.pdf")

#Passo 2; definir titulo:
pdf.setTitle("Titulo")

#Passo 3; add testo:
pdf.drawString(100, 750, "Titulo")

#Passo 4; inserindo um subtitulo:
pdf.setFont("Helvetica-Bold", 14) #define fonte e tamanho da letra
pdf.drawString(100, 720, "subtitulo")

#Passo 5; criar lista:
Lista = [
    '- Item 1',
    '- Item 2',
    '- Item 3',
    '- Item 4'
]

#Passo 6; escrever os itens no PDF:
y = 700 #Posição inicial na vertical
for item in Lista:
    pdf.setFont("Helvetica", 12)
    pdf.drawString(120, y, item)
    y -= 20 #Mover para baixo o texto a ser inserido

#Passo 7; salvando o arquivo:
pdf.save()
print('arquivo criado com sucesso!')
