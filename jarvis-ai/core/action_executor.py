from modules.command_parser import command_parser
from modules.app_control import app_controller
from modules.mouse_control import mouse_controller
from modules.keyboard_control import keyboard_controller
from modules.system_control import system_info
import webbrowser

class ActionExecutor:
    def __init__(self):
        self.action_handlers = {
            'open_youtube': self.open_youtube,
            'search_youtube': self.search_youtube,
            'open_app': self.open_app,
            'search': self.search_google,
            'mouse_move': self.mouse_move,
            'mouse_click': self.mouse_click,
            'mouse_double_click': self.mouse_double_click,
            'mouse_right_click': self.mouse_right_click,
            'mouse_scroll': self.mouse_scroll,
            'system_info': self.system_info,
            'volume_up': self.volume_up,
            'volume_down': self.volume_down,
            'volume_mute': self.volume_mute,
            'close_window': self.close_window,
            'minimize_window': self.minimize_window,
            'maximize_window': self.maximize_window,
            'type_text': self.type_text,
            'chat': self.chat
        }
    
    def execute(self, action, params=None):
        handler = self.action_handlers.get(action)
        if handler:
            try:
                return handler(params)
            except Exception as e:
                return f"Error ejecutando acción: {e}"
        return f"Acción '{action}' no reconocida"
    
    def open_youtube(self, params):
        return app_controller.open_app('youtube')
    
    def search_youtube(self, params):
        if params:
            url = f"https://www.youtube.com/results?search_query={params.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Buscando '{params}' en YouTube..."
        return app_controller.open_app('youtube')
    
    def open_app(self, app_name):
        return app_controller.open_app(app_name)
    
    def search_google(self, query):
        if query:
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Buscando '{query}' en Google..."
        return "Indica qué quieres buscar"
    
    def mouse_move(self, direction):
        return mouse_controller.move(direction)
    
    def mouse_click(self, params):
        return mouse_controller.click('left')
    
    def mouse_double_click(self, params):
        return mouse_controller.double_click()
    
    def mouse_right_click(self, params):
        return mouse_controller.right_click()
    
    def mouse_scroll(self, clicks):
        return mouse_controller.scroll(clicks)
    
    def system_info(self, params):
        return system_info.format_all_info()
    
    def volume_up(self, params):
        keyboard_controller.press_combination('volumeup')
        return "Subiendo volumen"
    
    def volume_down(self, params):
        keyboard_controller.press_combination('volumedown')
        return "Bajando volumen"
    
    def volume_mute(self, params):
        keyboard_controller.press_combination('volumemute')
        return "Silenciando"
    
    def close_window(self, params):
        keyboard_controller.close_window()
        return "Cerrando ventana"
    
    def minimize_window(self, params):
        keyboard_controller.press_combination('win', 'down')
        return "Minimizando ventana"
    
    def maximize_window(self, params):
        keyboard_controller.press_combination('win', 'up')
        return "Maximizando ventana"
    
    def type_text(self, text):
        return keyboard_controller.type_text(text)
    
    def chat(self, text):
        return None

action_executor = ActionExecutor()
