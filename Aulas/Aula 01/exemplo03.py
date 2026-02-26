import pyautogui

senha = pyautogui.password("informe sua senha:")

if senha == "admin":
    pyautogui.alert("Acesso concedido")
else:
    pyautogui.alert("Acesso negado")
