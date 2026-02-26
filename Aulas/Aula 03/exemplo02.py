import pyautogui

#capturar uma imagem da tela:
screenshot = pyautogui.screenshot()
screenshot.save("Imagem_tela.png")
print("Imagem salva com sucesso!!")
