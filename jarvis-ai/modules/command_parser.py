import webbrowser
import json
import re

class CommandParser:
    def __init__(self):
        self.commands = {
            'open_youtube': self.parse_youtube,
            'open_app': self.parse_open_app,
            'mouse_action': self.parse_mouse,
            'search': self.parse_search,
            'system_info': self.parse_system_info,
            'volume': self.parse_volume,
            'window': self.parse_window,
            'close': self.parse_close,
            'type': self.parse_type
        }
    
    def parse_youtube(self, text):
        text = text.strip()
        if not re.search(r"\byoutube\b", text, flags=re.IGNORECASE):
            return None

        search = re.sub(
            r"^(?:abre|abrir|inicia|ejecuta|busca|reproduce)\s+",
            "", text, count=1, flags=re.IGNORECASE,
        )
        search = re.sub(r"\b(?:en\s+)?youtube\b", "", search, count=1, flags=re.IGNORECASE).strip()
        return ("search_youtube", search) if search else ("open_youtube", None)

    def parse_open_app(self, text):
        apps = {
            'youtube': 'youtube',
            'chrome': 'chrome',
            'google chrome': 'chrome',
            'google': 'google',
            'notepad': 'notepad',
            'bloc de notas': 'notepad',
            'calculadora': 'calculadora',
            'explorador': 'explorador',
            'archivos': 'explorador',
            'spotify': 'spotify',
            'discord': 'discord',
            'whatsapp': 'whatsapp',
            'terminal': 'terminal',
            'cmd': 'cmd',
            'powershell': 'powershell',
            'vscode': 'vscode',
            'visual studio code': 'vscode',
            'edge': 'edge',
            'microsoft edge': 'edge',
            'paint': 'paint',
            'word': 'word',
            'excel': 'excel',
            'configuracion': 'configuracion',
            'settings': 'configuracion',
            'cámara': 'cámara',
            'camera': 'cámara'
        }
        
        text_lower = text.lower()
        for app_name, app_key in apps.items():
            if app_name in text_lower:
                if any(word in text_lower for word in ['abre', 'abrir', 'ejecuta', 'inicia', 'abre']):
                    return ('open_app', app_key)
        return None
    
    def parse_mouse(self, text):
        text_lower = text.lower()
        
        if 'mueve' in text_lower or 'mover' in text_lower:
            if 'arriba' in text_lower:
                return ('mouse_move', 'arriba')
            if 'abajo' in text_lower:
                return ('mouse_move', 'abajo')
            if 'izquierda' in text_lower:
                return ('mouse_move', 'izquierda')
            if 'derecha' in text_lower:
                return ('mouse_move', 'derecha')
        
        if 'clic' in text_lower or 'click' in text_lower:
            if 'doble' in text_lower or 'dobleclick' in text_lower:
                return ('mouse_double_click', None)
            if 'derecho' in text_lower:
                return ('mouse_right_click', None)
            return ('mouse_click', None)
        
        if 'scroll' in text_lower:
            if 'arriba' in text_lower:
                return ('mouse_scroll', -100)
            if 'abajo' in text_lower:
                return ('mouse_scroll', 100)
            return ('mouse_scroll', 100)
        
        return None
    
    def parse_search(self, text):
        text_lower = text.lower()
        if any(word in text_lower for word in ['busca', 'buscar', 'googlea', 'búscame']):
            search = text
            for word in ['busca', 'buscar', 'googlea', 'búscame', 'en google', 'en youtube']:
                search = search.replace(word, '')
            search = search.strip()
            if 'youtube' in text_lower:
                return ('search_youtube', search)
            return ('search', search)
        return None
    
    def parse_system_info(self, text):
        text_lower = text.lower()
        if any(word in text_lower for word in ['información', 'info', 'sistema', 'status', 'estado', 'specs']):
            return ('system_info', None)
        return None
    
    def parse_volume(self, text):
        text_lower = text.lower()
        if 'volumen' in text_lower or 'volúmen' in text_lower:
            if 'sube' in text_lower or 'aumenta' in text_lower:
                return ('volume_up', None)
            if 'baja' in text_lower or 'disminuye' in text_lower:
                return ('volume_down', None)
            if 'mute' in text_lower or 'silencia' in text_lower:
                return ('volume_mute', None)
        return None
    
    def parse_window(self, text):
        text_lower = text.lower()
        if 'ventana' in text_lower:
            if 'cierra' in text_lower:
                return ('close_window', None)
            if 'minimiza' in text_lower:
                return ('minimize_window', None)
            if 'maximiza' in text_lower:
                return ('maximize_window', None)
        return None
    
    def parse_close(self, text):
        text_lower = text.lower()
        if any(word in text_lower for word in ['cerrar', 'cierra', 'close']):
            if 'youtube' in text_lower:
                return ('close_app', 'chrome')
            if 'chrome' in text_lower:
                return ('close_app', 'chrome')
        return None
    
    def parse_type(self, text):
        text_lower = text.lower()
        if any(word in text_lower for word in ['escribe', 'escribir', 'tipo', 'escribeme']):
            words = text.split()
            ignore_words = ['escribe', 'escribir', 'tipo', 'escribeme', 'que', 'diga', 'dice', 'en']
            text_to_write = ' '.join([w for w in words if w.lower() not in ignore_words])
            if text_to_write:
                return ('type_text', text_to_write)
        return None
    
    def parse(self, text):
        text_lower = text.lower()
        
        for command_type in ['open_youtube', 'open_app', 'mouse_action', 'search', 'system_info', 'volume', 'window', 'close', 'type']:
            result = self.commands[command_type](text)
            if result:
                return result
        
        return ('chat', text)

command_parser = CommandParser()
