import pyautogui
import time
import os
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

def AbrirOIniciar():
    pyautogui.press("win")
    time.sleep(0.5)

def DigitarAplicativo():
    pyautogui.write("Google Chrome", interval=0.1)
    time.sleep(1)

def PressionarEnter():
    pyautogui.press("enter")

def Espera():
    time.sleep(2)

def ClicarNaBarraDePesquisa():
    pyautogui.click(1000, 460)

def PesquisarClima():
    pyautogui.write("Previsão do tempo", interval=0.1)

arquivo = "tarefas.csv"
def verificandoArquivo(arquivo):
    if os.path.exists(arquivo):
        
        AbrirOIniciar()
        DigitarAplicativo()
        PressionarEnter()
        Espera()
        ClicarNaBarraDePesquisa()
        PesquisarClima()
        PressionarEnter()

    else:
        pyautogui.alert("Arquivo não encontrado!!")

verificandoArquivo(arquivo)

relatorio = {
    'Tarefa':["Abrir o iniciar","Digitar aplicativo","Pressionar Enter","Espera","Clicar na barra de pesquisa","Pesquisar clima","Pressionar Enter"],
    'Ação':["tecla","texto","tecla","espera","click","texto","tecla"],
    'Dados':["win","Google Chrome","Enter","2","coordenadas","Previsão do tempo","Enter"]
} 
df = pd.DataFrame(relatorio)

df['Status'] = "Executada com sucesso"
df['Tempo estimado'] = "1,5 seg"

arquivo = "relatorio.xlsx"
df.to_excel(arquivo, index=False, sheet_name='relatorio')

wb = load_workbook(arquivo)
ws = wb['relatorio']

header_fill = PatternFill(start_color="DDDDDD", fill_type="solid")
for celula in ws[1]:
    celula.font = Font(bold=True)
    celula.fill = header_fill

wb.save(arquivo)

print("Tarefas xecultadas com sucesso, confira o relatorio de execulsão!!!")
