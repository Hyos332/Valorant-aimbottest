import pyautogui
import time

def test_mouse():
    print("Probando movimiento del ratón en 3 segundos...")
    time.sleep(3)
    
    print("Moviendo ratón 100 píxeles a la derecha...")
    pyautogui.moveRel(100, 0)
    time.sleep(1)
    
    print("Moviendo ratón 100 píxeles hacia abajo...")
    pyautogui.moveRel(0, 100)
    time.sleep(1)
    
    print("Moviendo ratón de vuelta...")
    pyautogui.moveRel(-100, -100)
    
    print("Haciendo clic...")
    pyautogui.click()
    
    print("¡Test completado!")

if __name__ == "__main__":
    test_mouse()