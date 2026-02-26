import os 
import pyautogui

def verificarArquivo(nomeAquivo):
    if os.path.exists(nomeAquivo):
        pyautogui.alert("Arquivo encontrado!")
    else:
        pyautogui.alert("Arquivo não encontrado")

def verificarUsuario(senha):
    if senha == "opa":
        verificarArquivo("dados.csv")
        local = "C:/Users/gabri/Documents/Faculdade/3º Semestre"
        listarArquivos(local)
    else:
        pyautogui.alert("senha invalida! finalizando processo...")

def listarArquivos(diretorio):
    for arquivo in os.listdir(diretorio):
        print(f"Processando: {arquivo}")
    print("Processo finalizado...")

usuario = pyautogui.password("Informe a senha: ")
verificarUsuario(usuario)
