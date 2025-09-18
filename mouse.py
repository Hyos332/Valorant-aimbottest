import win32api
import win32con
import threading
import time

class Mouse:
    """
    The Mouse class is responsible for managing mouse movement and clicks using win32api.
    """
    
    def __init__(self):
        """
        Initializes the Mouse class.
        """
        self.lock = threading.Lock()
        # Inicializar remainder attributes
        self.remainder_x = 0.0
        self.remainder_y = 0.0
        
        print("🖱️ Mouse inicializado con win32api")
        
    def move(self, x, y):
        """
        Sends a mouse movement command using win32api.

        Args:
            x (float): The movement along the x-axis.
            y (float): The movement along the y-axis.
        """
        # Add the remainder from the previous calculation
        x += self.remainder_x
        y += self.remainder_y

        # Round x and y, and calculate the new remainder
        move_x = int(x)
        move_y = int(y)
        self.remainder_x = x - move_x
        self.remainder_y = y - move_y

        if move_x != 0 or move_y != 0:
            with self.lock:
                try:
                    # Obtener posición actual del cursor
                    current_x, current_y = win32api.GetCursorPos()
                    
                    # Calcular nueva posición
                    new_x = current_x + move_x
                    new_y = current_y + move_y
                    
                    # Asegurarse de que no se salga de los límites de pantalla
                    screen_width = win32api.GetSystemMetrics(0)
                    screen_height = win32api.GetSystemMetrics(1)
                    
                    new_x = max(0, min(screen_width - 1, new_x))
                    new_y = max(0, min(screen_height - 1, new_y))
                    
                    # Mover cursor usando SetCursorPos
                    win32api.SetCursorPos((new_x, new_y))
                    
                    print(f"🖱️ Cursor movido de ({current_x}, {current_y}) a ({new_x}, {new_y}) (delta: {move_x}, {move_y})")
                    
                except Exception as e:
                    print(f"❌ Error moviendo ratón: {e}")

    def click(self):
        """
        Sends a mouse click command using win32api.
        """
        with self.lock: 
            try:
                # Obtener posición actual
                x, y = win32api.GetCursorPos()
                
                # Hacer clic izquierdo usando mouse_event
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
                time.sleep(0.01)  # Pequeña pausa
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
                
                print(f"🔫 Clic realizado en ({x}, {y})")
                
            except Exception as e:
                print(f"❌ Error haciendo clic: {e}")
    
    def is_connected(self):
        """Siempre retorna True ya que no necesitamos conexión"""
        return True