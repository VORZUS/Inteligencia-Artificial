#!/usr/bin/env python3
"""
JARVIS AI Assistant - GUI Version
Graphical interface for JARVIS with Blackbox AI integration
"""

import sys
import os
import tkinter as tk
from tkinter import scrolledtext, ttk
from tkinter import messagebox
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.config import config
from core.blackbox_api import blackbox
from core.action_executor import action_executor
from modules.command_parser import command_parser
from modules.system_control import system_info

class JarvisGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("JARVIS AI Assistant")
        self.root.geometry("900x700")
        self.root.configure(bg='#1a1a2e')
        
        self.voice_enabled = tk.BooleanVar(value=config.get("voice_enabled", True))
        self.setup_styles()
        self.create_widgets()
        
        self.conversation_history = []
        
    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.style.configure('Title.TLabel', 
                            background='#1a1a2e', 
                            foreground='#00d4ff',
                            font=('Consolas', 24, 'bold'))
        
        self.style.configure('Subtitle.TLabel',
                            background='#1a1a2e',
                            foreground='#888888',
                            font=('Consolas', 10))
        
        self.style.configure('Info.TLabel',
                            background='#1a1a2e',
                            foreground='#aaaaaa',
                            font=('Consolas', 9))
    
    def create_widgets(self):
        title_frame = tk.Frame(self.root, bg='#1a1a2e')
        title_frame.pack(fill=tk.X, pady=20)
        
        title_label = ttk.Label(title_frame, text="JARVIS", style='Title.TLabel')
        title_label.pack()
        
        subtitle_label = ttk.Label(title_frame, text="Just A Rather Very Intelligent System", style='Subtitle.TLabel')
        subtitle_label.pack()
        
        button_frame = tk.Frame(self.root, bg='#1a1a2e')
        button_frame.pack(fill=tk.X, pady=10, padx=20)
        
        commands_frame = tk.LabelFrame(button_frame, text="Acciones Rápidas", bg='#1a1a2e', 
                                       fg='#00d4ff', font=('Consolas', 10))
        commands_frame.pack(side=tk.LEFT, padx=5)
        
        quick_commands = [
            ("YouTube", lambda: self.execute_quick("Abre YouTube")),
            ("Chrome", lambda: self.execute_quick("Abre Chrome")),
            ("Calculadora", lambda: self.execute_quick("Abre Calculadora")),
            ("Info Sistema", self.show_system_info),
            ("Limpiar", self.clear_chat),
        ]
        
        for text, cmd in quick_commands:
            btn = tk.Button(commands_frame, text=text, command=cmd,
                          bg='#16213e', fg='#00d4ff', relief='flat',
                          font=('Consolas', 9), padx=10, pady=5)
            btn.pack(side=tk.LEFT, padx=2)
        
        voice_frame = tk.Frame(button_frame, bg='#1a1a2e')
        voice_frame.pack(side=tk.RIGHT)
        
        voice_check = tk.Checkbutton(voice_frame, text="Voz", variable=self.voice_enabled,
                                    bg='#1a1a2e', fg='#00d4ff', selectcolor='#16213e',
                                    font=('Consolas', 9))
        voice_check.pack(side=tk.RIGHT)
        
        chat_frame = tk.Frame(self.root, bg='#0f0f23')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.chat_area = scrolledtext.ScrolledText(chat_frame, 
                                                   bg='#0f0f23', fg='#e0e0e0',
                                                   font=('Consolas', 10),
                                                   insertbackground='#00d4ff',
                                                   relief='flat',
                                                   wrap=tk.WORD)
        self.chat_area.pack(fill=tk.BOTH, expand=True)
        
        self.add_message("JARVIS", "¡Hola! Soy JARVIS. ¿En qué puedo ayudarte hoy?", '#00d4ff')
        
        input_frame = tk.Frame(self.root, bg='#1a1a2e')
        input_frame.pack(fill=tk.X, padx=20, pady=15)
        
        self.input_entry = tk.Entry(input_frame, 
                                    bg='#16213e', fg='#00d4ff',
                                    font=('Consolas', 11),
                                    insertbackground='#00d4ff',
                                    relief='flat')
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8)
        self.input_entry.bind('<Return>', self.send_message)
        
        send_btn = tk.Button(input_frame, text="Enviar", 
                            command=self.send_message,
                            bg='#00d4ff', fg='#1a1a2e',
                            font=('Consolas', 10, 'bold'),
                            relief='flat', padx=20, pady=5)
        send_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        help_btn = tk.Button(input_frame, text="?", 
                            command=self.show_help,
                            bg='#16213e', fg='#00d4ff',
                            font=('Consolas', 10, 'bold'),
                            relief='flat', padx=15, pady=5)
        help_btn.pack(side=tk.RIGHT)
        
        status_frame = tk.Frame(self.root, bg='#16213e', height=30)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = tk.Label(status_frame, text="Listo", 
                                    bg='#16213e', fg='#888888',
                                    font=('Consolas', 8))
        self.status_label.pack(side=tk.LEFT, padx=10)
        
        mouse_frame = tk.LabelFrame(status_frame, text="Control Mouse", 
                                    bg='#16213e', fg='#00d4ff',
                                    font=('Consolas', 8))
        mouse_frame.pack(side=tk.RIGHT, padx=5)
        
        mouse_btns = [
            ("↑", lambda: self.execute_quick("Mueve arriba")),
            ("↓", lambda: self.execute_quick("Mueve abajo")),
            ("←", lambda: self.execute_quick("Mueve izquierda")),
            ("→", lambda: self.execute_quick("Mueve derecha")),
            ("clic", lambda: self.execute_quick("clic")),
        ]
        
        for text, cmd in mouse_btns:
            btn = tk.Button(mouse_frame, text=text, command=cmd,
                          bg='#1a1a2e', fg='#00d4ff',
                          font=('Consolas', 8), padx=5, pady=2)
            btn.pack(side=tk.LEFT, padx=1)
    
    def add_message(self, sender, message, color='#00d4ff'):
        self.chat_area.configure(state='normal')
        self.chat_area.insert(tk.END, f"\n{sender}: ", 'sender_tag')
        self.chat_area.insert(tk.END, f"{message}\n")
        self.chat_area.configure(state='disabled')
        self.chat_area.see(tk.END)
    
    def send_message(self, event=None):
        message = self.input_entry.get().strip()
        if not message:
            return
        
        self.input_entry.delete(0, tk.END)
        self.add_message("Tú", message, '#ffffff')
        self.status_label.config(text="Procesando...")
        
        thread = threading.Thread(target=self.process_message, args=(message,))
        thread.daemon = True
        thread.start()
    
    def process_message(self, message):
        try:
            command, params = command_parser.parse(message)
            
            if command != 'chat':
                result = action_executor.execute(command, params)
                if result:
                    self.root.after(0, lambda: self.add_message("JARVIS", str(result), '#00ff00'))
            
            response = blackbox.chat(message)
            if response:
                self.root.after(0, lambda: self.add_message("JARVIS", response))
            
            self.root.after(0, lambda: self.status_label.config(text="Listo"))
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, lambda: self.add_message("JARVIS", error_msg, '#ff4444'))
            self.root.after(0, lambda: self.status_label.config(text="Error"))
    
    def execute_quick(self, command):
        self.input_entry.delete(0, tk.END)
        self.input_entry.insert(0, command)
        self.send_message()
    
    def show_system_info(self):
        info = system_info.format_all_info()
        self.add_message("JARVIS", info, '#00ff00')
    
    def clear_chat(self):
        self.chat_area.configure(state='normal')
        self.chat_area.delete(1.0, tk.END)
        self.chat_area.configure(state='disabled')
        self.add_message("JARVIS", "Chat limpiado. ¿En qué puedo ayudarte?", '#00d4ff')
    
    def show_help(self):
        help_text = """
COMANDOS DE EJEMPLO:

• "Abre YouTube"
• "Abre Chrome"
• "Abre Calculadora"
• "Abre Discord"
• "Abre Spotify"
• "Abre bloc de notas"
• "Abre terminal"

• "Mueve arriba/abajo/izquierda/derecha"
• "clic" / "doble clic" / "clic derecho"

• "Busca [tema]" - Buscar en Google
• "Busca en YouTube [video]"

• "Estado del sistema"
• "Sube volumen" / "Baja volumen"
• "Cierra ventana"

• "Escribe [texto]"
"""
        self.add_message("JARVIS", help_text, '#ffff00')
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    gui = JarvisGUI()
    gui.run()
