import pyautogui
import time

x, y = pyautogui.position()
time.sleep(6)
print(f'x={x}, y={y}')


pyautogui.click(1000, 470)
