import cv2
import numpy as np
from capture import Capture
import win32api

def test_capture():
    # Misma región que usa el colorbot
    screen_width = win32api.GetSystemMetrics(0)
    screen_height = win32api.GetSystemMetrics(1)
    
    capture_region = [
        screen_width // 2 - 100,  # x
        screen_height // 2 - 75,  # y
        200,                      # width
        150                       # height
    ]
    
    print(f"Capturando región: {capture_region}")
    
    capture = Capture()
    
    while True:
        # Capturar frame
        frame = capture.get_screenshot(capture_region)
        
        # Convertir a HSV para análisis
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Detectar púrpura
        lower_purple = np.array([120, 40, 40])
        upper_purple = np.array([170, 255, 255])
        mask = cv2.inRange(hsv, lower_purple, upper_purple)
        
        # Mostrar frame original y máscara
        cv2.imshow('Frame Original', frame)
        cv2.imshow('Detección Púrpura', mask)
        
        # Salir con 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cv2.destroyAllWindows()

if __name__ == "__main__":
    test_capture()