import pyautogui
import time

#descobrindo a posição do mouse:
print("Mova o mause para descobrir a posição do cursor: ")

try:
    while True:
        x, y = pyautogui.position()
        print(f"Posição atual: x= {x}, y= {y}", end="\r")
        #time.sleep(0.5)
except KeyboardInterrupt:
    print("\nCaptura interrompida")
    
