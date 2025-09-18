import win32api
import time

def test_win32_mouse():
    print("🖱️ Probando movimiento con win32api...")
    
    # Obtener posición actual
    x, y = win32api.GetCursorPos()
    print(f"Posición inicial: ({x}, {y})")
    
    print("Moviendo en 3 segundos...")
    time.sleep(3)
    
    # Mover a la derecha
    new_x = x + 100
    new_y = y
    win32api.SetCursorPos((new_x, new_y))
    print(f"Movido a: ({new_x}, {new_y})")
    
    time.sleep(1)
    
    # Mover hacia abajo
    new_x = x + 100
    new_y = y + 100
    win32api.SetCursorPos((new_x, new_y))
    print(f"Movido a: ({new_x}, {new_y})")
    
    time.sleep(1)
    
    # Volver a posición original
    win32api.SetCursorPos((x, y))
    print(f"Vuelto a: ({x}, {y})")
    
    print("✅ Test completado")

if __name__ == "__main__":
    test_win32_mouse()