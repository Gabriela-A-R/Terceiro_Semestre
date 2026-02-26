import pyautogui
import time

#definir area:
AREA_X1, AREA_Y1 = 500, 300 #canto superior e
AREA_X2, AREA_Y2 = 600, 400 #canto inferior d

print("mova o cursor para exibir sua posição")

while True:
    x, y = pyautogui.position()#captura a posição do mouse

    #verificar se o cursos estão dentro da area definida:
    if AREA_X1 <= x <= AREA_X2 and AREA_Y1 <= y <= AREA_Y2:
        pyautogui.click(x,y) #simula o clik
        print(f"clique automatico em: X = {x}, Y = {y}")
        time.sleep(2)
    else:
        print(f"cursor fora da area: X = {x}, Y = {y}")
    
    time.sleep(1)