import pyautogui
import keyboard
import time

class KeyboardController:
    def __init__(self):
        pyautogui.FAILSAFE = True
        
    def type_text(self, text):
        pyautogui.write(text, interval=0.02)
        return f"Texto escrito: '{text[:20]}...'" if len(text) > 20 else f"Texto escrito: '{text}'"
    
    def press_key(self, key):
        key_map = {
            'enter': 'enter',
            'tab': 'tab',
            'escape': 'esc',
            'espacio': 'space',
            'space': 'space',
            'backspace': 'backspace',
            'suprimir': 'delete',
            'delete': 'delete',
            'intro': 'enter'
        }
        mapped_key = key_map.get(key.lower(), key)
        pyautogui.press(mapped_key)
        return f"Tecla '{mapped_key}' presionada"
    
    def press_combination(self, *keys):
        pyautogui.hotkey(*keys)
        return f"Combinación: {' + '.join(keys)}"
    
    def hold_key(self, key, duration=1):
        pyautogui.keyDown(key)
        time.sleep(duration)
        pyautogui.keyUp(key)
        return f"Tecla '{key}' mantenida por {duration}s"
    
    def select_all(self):
        return self.press_combination('ctrl', 'a')
    
    def copy(self):
        return self.press_combination('ctrl', 'c')
    
    def paste(self):
        return self.press_combination('ctrl', 'v')
    
    def cut(self):
        return self.press_combination('ctrl', 'x')
    
    def undo(self):
        return self.press_combination('ctrl', 'z')
    
    def redo(self):
        return self.press_combination('ctrl', 'y')
    
    def save(self):
        return self.press_combination('ctrl', 's')
    
    def find(self):
        return self.press_combination('ctrl', 'f')
    
    def close_window(self):
        return self.press_combination('alt', 'f4')
    
    def switch_window(self):
        return self.press_combination('alt', 'tab')
    
    def new_tab(self):
        return self.press_combination('ctrl', 't')
    
    def close_tab(self):
        return self.press_combination('ctrl', 'w')
    
    def refresh(self):
        return self.press_combination('ctrl', 'r')
    
    def screenshot(self):
        return self.press_combination('win', 'printscreen')

keyboard_controller = KeyboardController()
