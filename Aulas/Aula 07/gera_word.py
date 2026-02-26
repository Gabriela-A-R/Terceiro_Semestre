from docx import Document

#Passo 1; criar um novo documento:
documento = Document()

#Passo 2; add um titulo:
documento.add_heading('ESTOU SENDO CRIADO AUTOMATICO', level=1) #level = titulo, subtitulo, vai do 1 ao 4

#Passo 3; add um paragrafo com texto:
documento.add_paragraph('Como o titulo diz eu fui gerado automaticamente, e devo minha criação interamente a minha mãe, gabs a engraçadinha...')
documento.add_paragraph('Esse é o segundo paragrafo que eu escrevo, é eu sou um divo S2.')

#Passo 4; add um subtitulo:
documento.add_heading('PARTIU FALAR MAIS', level=2)

#Passo 5; add uma lista:
Falas = [
    'Gosto muito de falar',
    'Mamãe disse que eu sou um divo',
    'E eu sou mesmo um divo',
    'Gosto muito de divar'
]
for fala in Falas:
    documento.add_paragraph(fala, style='List Bullet') #formatando a lista com bolinhas na frente

#Passo 6: consideraçoes finais:
documento.add_heading('Considerações finais:', level=2)
documento.add_paragraph('Eu achei muito massa colaborar com mamãe, e deixa-la, felizinha. OBS: ela é muito infeliz com Apis.')

#Passo 7: salvando o arquivo:
documento.save('EU_SOU_DIVO.docx')
print('arquivo criado com sucesso!')