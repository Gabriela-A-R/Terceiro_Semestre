import os
import pyautogui

arquivo = "dados.csv"
if os.path.exists(arquivo):
    pyautogui.alert("Arquivo encontrado!")
else:
    pyautogui.alert("Arquivo não encontrado.")