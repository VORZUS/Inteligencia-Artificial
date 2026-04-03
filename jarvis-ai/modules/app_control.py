import subprocess
import webbrowser
import os
import sys

class AppController:
    def __init__(self):
        self.apps = {
            'youtube': self.open_youtube,
            'chrome': self.open_chrome,
            'google': self.open_google,
            'notepad': self.open_notepad,
            'bloc de notas': self.open_notepad,
            'calculadora': self.open_calculator,
            'explorador': self.open_explorer,
            'explorador de archivos': self.open_explorer,
            'archivos': self.open_explorer,
            'spotify': self.open_spotify,
            'discord': self.open_discord,
            'whatsapp': self.open_whatsapp,
            'terminal': self.open_terminal,
            'cmd': self.open_cmd,
            'powershell': self.open_powershell,
            'vscode': self.open_vscode,
            'visual studio': self.open_vscode,
            'microsoft edge': self.open_edge,
            'edge': self.open_edge,
            'word': self.open_word,
            'excel': self.open_excel,
            'powershell': self.open_powershell,
            'navegador': self.open_default_browser,
            'bloc': self.open_notepad,
            'paint': self.open_paint,
            'configuracion': self.open_settings,
            'settings': self.open_settings,
            'cámara': self.open_camera,
            'camera': self.open_camera,
        }
    
    def open_youtube(self):
        webbrowser.open('https://www.youtube.com')
        return "Abriendo YouTube..."
    
    def open_google(self):
        webbrowser.open('https://www.google.com')
        return "Abriendo Google..."
    
    def open_chrome(self):
        try:
            subprocess.Popen(['start', 'chrome'], shell=True)
            return "Abriendo Google Chrome..."
        except:
            return "No se pudo abrir Chrome"
    
    def open_edge(self):
        try:
            subprocess.Popen(['start', 'msedge'], shell=True)
            return "Abriendo Microsoft Edge..."
        except:
            return "No se pudo abrir Edge"
    
    def open_notepad(self):
        try:
            subprocess.Popen(['notepad.exe'])
            return "Abriendo Bloc de notas..."
        except:
            return "No se pudo abrir Bloc de notas"
    
    def open_calculator(self):
        try:
            subprocess.Popen(['calc.exe'])
            return "Abriendo Calculadora..."
        except:
            return "No se pudo abrir Calculadora"
    
    def open_explorer(self):
        try:
            subprocess.Popen(['explorer.exe'])
            return "Abriendo Explorador de archivos..."
        except:
            return "No se pudo abrir Explorador"
    
    def open_spotify(self):
        try:
            os.startfile('spotify.exe')
            return "Abriendo Spotify..."
        except:
            return "No se encontró Spotify"
    
    def open_discord(self):
        try:
            os.startfile('Discord.exe')
            return "Abriendo Discord..."
        except:
            return "No se encontró Discord"
    
    def open_whatsapp(self):
        webbrowser.open('https://web.whatsapp.com')
        return "Abriendo WhatsApp Web..."
    
    def open_terminal(self):
        try:
            subprocess.Popen(['start', 'cmd'], shell=True)
            return "Abriendo Terminal..."
        except:
            return "No se pudo abrir Terminal"
    
    def open_cmd(self):
        try:
            subprocess.Popen(['cmd.exe'])
            return "Abriendo CMD..."
        except:
            return "No se pudo abrir CMD"
    
    def open_powershell(self):
        try:
            subprocess.Popen(['start', 'powershell'], shell=True)
            return "Abriendo PowerShell..."
        except:
            return "No se pudo abrir PowerShell"
    
    def open_vscode(self):
        try:
            subprocess.Popen(['code'])
            return "Abriendo Visual Studio Code..."
        except:
            return "No se pudo abrir VSCode"
    
    def open_word(self):
        try:
            subprocess.Popen(['start', 'winword'], shell=True)
            return "Abriendo Microsoft Word..."
        except:
            return "No se pudo abrir Word"
    
    def open_excel(self):
        try:
            subprocess.Popen(['start', 'excel'], shell=True)
            return "Abriendo Microsoft Excel..."
        except:
            return "No se pudo abrir Excel"
    
    def open_paint(self):
        try:
            subprocess.Popen(['mspaint.exe'])
            return "Abriendo Paint..."
        except:
            return "No se pudo abrir Paint"
    
    def open_settings(self):
        try:
            subprocess.Popen(['start', 'ms-settings:'], shell=True)
            return "Abriendo Configuración..."
        except:
            return "No se pudo abrir Configuración"
    
    def open_camera(self):
        try:
            subprocess.Popen(['start', 'microsoft.windows.camera:'], shell=True)
            return "Abriendo Cámara..."
        except:
            return "No se pudo abrir Cámara"
    
    def open_default_browser(self):
        webbrowser.open('https://www.google.com')
        return "Abriendo navegador..."
    
    def open_app(self, app_name):
        app_name_lower = app_name.lower().strip()
        
        for key, func in self.apps.items():
            if key in app_name_lower:
                return func()
        
        return f"Aplicación '{app_name}' no reconocida. Prueba con YouTube, Chrome, Calculadora, etc."
    
    def search_web(self, query):
        webbrowser.open(f'https://www.google.com/search?q={query}')
        return f"Buscando '{query}' en Google..."

app_controller = AppController()
