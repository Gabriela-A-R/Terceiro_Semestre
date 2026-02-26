'''
1. clicar no iniciar
2. pesquisar o bloco de notas
3. pressionar a tecla enter
4. digitar um texto dentro do bloco de notas
5. salvar
6. fechar o bloco de notas
PROGRAMA:
'''

import pyautogui
import time #para determinar o tempo dentro do codigo
import os
from datetime import datetime

pyautogui.PAUSE = 2 #pede para dar um pause de 2 segundo

os.system("taskkill/f /in notepad.exe") #fecha qualquer insatncia do bloco de notas antes de iniciar.

time.sleep(2)#aguarda pra garantir que foi fechado

#passo 1:
pyautogui.press("win")#press = precionar 

#passo 2 e 3:
pyautogui.write("Bloco de notas", interval =0.1) #writer = escrever
pyautogui.press("enter")

time.sleep(2) #aguardar pra abrir o bloco de notas antes de digitar

pyautogui.hotkey("ctrol", "n")
time.sleep(1)

#passo 4:
pyautogui.write("Eu sou incrivel, estou dirigando sozinho; ass PyautoGUI.")
#encerra a digitação

#passo 5:
pyautogui.hotkey("ctrl","shitf", "s") #hotkey = teclas de atalho
pyautogui.hotkey("f12")

time.sleep(2)# aguardar abrir a caixa de salvar

nome_arquivo = datetime.now().strftime("meu_arquivo_%Y%m%d_%H%M%S.txt")
pyautogui.write("Escrita automatica !!")#-> dando nome no arquivo.
pyautogui.press("enter")#pra salvar

time.sleep(2)#garante que ta salvo

#passo 6:
pyautogui.hotkey("alt", "f4")
time.sleep(1)#garantir que foi encerrado
os.system("taskkill /f /im notepad.exe")
#FIM:
print("Automação concluida com sucesso!!")
