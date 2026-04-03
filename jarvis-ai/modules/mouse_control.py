import pyautogui
import time
import math
from datetime import datetime

class MouseController:
    def __init__(self):
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.1
        self.speed = 1.0
        self.screen_width, self.screen_height = pyautogui.size()
        
    def move(self, direction, distance=100):
        distance = int(distance * self.speed)
        x, y = pyautogui.position()
        
        directions = {
            'arriba': (0, -distance),
            'abajo': (0, distance),
            'izquierda': (-distance, 0),
            'derecha': (distance, 0),
            'up': (0, -distance),
            'down': (0, distance),
            'left': (-distance, 0),
            'right': (distance, 0)
        }
        
        dx, dy = directions.get(direction.lower(), (0, 0))
        pyautogui.moveTo(x + dx, y + dy, duration=0.2)
        return f"Mouse movido {direction}"
    
    def move_to(self, x, y):
        pyautogui.moveTo(int(x), int(y), duration=0.3)
        return f"Mouse movido a ({x}, {y})"
    
    def click(self, button='left'):
        pyautogui.click(button=button)
        return f"Clic {button} realizado"
    
    def double_click(self):
        pyautogui.doubleClick()
        return "Doble clic realizado"
    
    def right_click(self):
        pyautogui.rightClick()
        return "Clic derecho realizado"
    
    def scroll(self, clicks):
        pyautogui.scroll(int(clicks))
        return f"Scroll de {clicks} unidades"
    
    def drag(self, start_x, start_y, end_x, end_y, duration=0.5):
        pyautogui.moveTo(start_x, start_y)
        pyautogui.drag(end_x - start_x, end_y - start_y, duration=duration)
        return f"Arrastrado de ({start_x}, {start_y}) a ({end_x}, {end_y})"
    
    def hover(self, x, y):
        pyautogui.moveTo(x, y)
        return f"Cursor en posición ({x}, {y})"
    
    def get_position(self):
        x, y = pyautogui.position()
        return f"Posición actual: ({x}, {y})"
    
    def smooth_move(self, target_x, target_y, steps=20):
        start_x, start_y = pyautogui.position()
        for i in range(steps + 1):
            progress = i / steps
            ease_progress = (1 - math.cos(progress * math.pi)) / 2
            current_x = start_x + (target_x - start_x) * ease_progress
            current_y = start_y + (target_y - start_y) * ease_progress
            pyautogui.moveTo(int(current_x), int(current_y))
            time.sleep(0.01)
        return f"Movimiento suave a ({target_x}, {target_y})"
    
    def set_speed(self, speed):
        self.speed = max(0.1, min(5.0, speed))
        return f"Velocidad del mouse: {self.speed}"

mouse_controller = MouseController()
