import mss
import numpy as np
import threading

class Capture:
    """
    The Capture class is responsible for capturing a specified region of the screen.
    """

    def __init__(self):
        """
        Initializes the Capture class with screen capture parameters.
        """
        # Usar thread local storage para MSS
        self.local = threading.local()
    
    def _get_sct(self):
        """Obtiene una instancia de MSS específica para el hilo actual"""
        if not hasattr(self.local, 'sct'):
            self.local.sct = mss.mss()
        return self.local.sct
    
    def get_screenshot(self, region):
        """
        Captures the screen based on the specified region and returns it as a numpy array.

        Args:
            region (tuple): A tuple containing the region coordinates (x, y, width, height).

        Returns:
            np.ndarray: The captured screen region as a numpy array.
        """
        monitor = {
            "top": region[1],
            "left": region[0], 
            "width": region[2],
            "height": region[3]
        }
        
        # Usar la instancia específica del hilo
        sct = self._get_sct()
        screenshot = sct.grab(monitor)
        img = np.array(screenshot)
        return img[:, :, :3]  # Remover canal alpha