import pyautogui
import time

try:
    while True:
        x, y = pyautogui.position()
        print(f"X: {x}, Y: {y}")
        time.sleep(0.5)
except KeyboardInterrupt:
    print("\nPrograma finalizado")