#!/usr/bin/env python3
"""
JARVIS AI Assistant
Blackbox AI powered PC control assistant for Windows 11
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.config import config
from core.blackbox_api import blackbox
from core.action_executor import action_executor
from modules.command_parser import command_parser
from modules.voice_control import voice_controller
from modules.system_control import system_info
import argparse

class Jarvis:
    def __init__(self):
        self.name = config.get("name", "JARVIS")
        self.wake_word = config.get("wake_word", "jarvis")
        self.voice_enabled = config.get("voice_enabled", True)
        self.running = True
        
    def print_banner(self):
        banner = f"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   ██╗  ██╗ █████╗ ██████╗     ███████╗██╗  ██╗███████╗███████╗   ║
║   ██║ ██╔╝██╔══██╗██╔══██╗    ██╔════╝██║  ██║██╔════╝██╔════╝   ║
║   █████╔╝ ███████║██████╔╝    ███████╗███████║█████╗  ███████╗   ║
║   ██╔═██╗ ██╔══██║██╔══██╗    ╚════██║██╔══██║██╔══╝  ╚════██║   ║
║   ██║  ██╗██║  ██║██║  ██║    ███████║██║  ██║███████╗███████║   ║
║   ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝    ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝   ║
║                                                              ║
║   Just A Rather Very Intelligent System                      ║
║   AI Assistant powered by Blackbox AI                        ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""
        print(banner)
    
    def process_input(self, user_input):
        if not user_input.strip():
            return
        
        command, params = command_parser.parse(user_input)
        
        if command != 'chat':
            result = action_executor.execute(command, params)
            if result:
                print(f"\n[JARVIS] {result}")
                if self.voice_enabled:
                    voice_controller.speak(str(result).replace('\n', ' '))
        
        response = blackbox.chat(user_input)
        
        if response:
            print(f"\n[JARVIS] {response}")
            if self.voice_enabled:
                voice_controller.speak(response.replace('\n', ' '))
    
    def interactive_mode(self):
        self.print_banner()
        print(f"Modo interactivo - Di '{self.wake_word}' para activar")
        print("Escribe 'ayuda' para ver comandos disponibles")
        print("Escribe 'salir' para terminar\n")
        
        if self.voice_enabled:
            try:
                voice_controller.calibrate_microphone()
            except Exception as e:
                print(f"Advertencia: No se pudo calibrar micrófono: {e}")
        
        while self.running:
            try:
                user_input = input(f"\n[Tú] ").strip()
                
                if user_input.lower() in ['salir', 'exit', 'quit', 'adiós']:
                    print(f"\n[JARVIS] Hasta pronto. Siempre a tu servicio.")
                    if self.voice_enabled:
                        voice_controller.speak("Hasta pronto. Siempre a tu servicio.")
                    break
                
                if user_input.lower() in ['ayuda', 'help']:
                    self.show_help()
                    continue
                
                if user_input.lower() in ['info', 'sistema', 'system']:
                    print(system_info.format_all_info())
                    continue
                
                self.process_input(user_input)
                
            except KeyboardInterrupt:
                print("\n\n[JARVIS] Interrumpido. Hasta luego.")
                if self.voice_enabled:
                    voice_controller.speak("Interrumpido. Hasta luego.")
                break
            except Exception as e:
                print(f"\n[JARVIS] Error: {e}")
    
    def voice_mode(self):
        self.print_banner()
        print("Modo voz activo - Di 'jarvis' para activar\n")
        
        try:
            voice_controller.calibrate_microphone()
        except Exception as e:
            print(f"Advertencia: No se pudo calibrar micrófono: {e}")
        
        voice_controller.speak(f"Hola, soy {self.name}. Di mi nombre para activarme.")
        
        while self.running:
            try:
                if voice_controller.listen_for_wake_word():
                    command = voice_controller.listen_command(timeout=15)
                    if command:
                        self.process_input(command)
            except KeyboardInterrupt:
                print("\n\nDeteniendo modo voz...")
                break
            except Exception as e:
                print(f"Error: {e}")
                continue
    
    def show_help(self):
        help_text = """
╔═══════════════════════════════════════════════════════════╗
║                    COMANDOS DISPONIBLES                    ║
╠═══════════════════════════════════════════════════════════╣
║                                                           ║
║  ABRIR APLICACIONES:                                      ║
║    • "Abre YouTube" - Abre YouTube                        ║
║    • "Abre Chrome" - Abre Google Chrome                  ║
║    • "Abre Calculadora" - Abre Calculadora                ║
║    • "Abre Discord" - Abre Discord                       ║
║    • "Abre Spotify" - Abre Spotify                        ║
║    • "Abre bloc de notas" - Abre editor de texto          ║
║    • "Abre terminal" - Abre CMD/PowerShell                ║
║                                                           ║
║  CONTROL DE MOUSE:                                        ║
║    • "Mueve arriba/abajo/izquierda/derecha" - Mueve mouse ║
║    • "Clic" - Clic izquierdo                              ║
║    • "Doble clic" - Doble clic                            ║
║    • "Clic derecho" - Menú contextual                     ║
║    • "Scroll arriba/abajo" - Scroll                       ║
║                                                           ║
║  BUSQUEDAS:                                               ║
║    • "Busca [tema]" - Busca en Google                     ║
║    • "Busca en YouTube [video]" - Busca en YouTube        ║
║                                                           ║
║  SISTEMA:                                                  ║
║    • "Estado del sistema" - Muestra información PC        ║
║    • "Sube volumen" - Sube el volumen                     ║
║    • "Baja volumen" - Baja el volumen                     ║
║                                                           ║
║  VENTANAS:                                                ║
║    • "Cierra ventana" - Cierra ventana actual             ║
║    • "Minimiza ventana" - Minimiza                        ║
║    • "Maximiza ventana" - Maximiza                        ║
║                                                           ║
║  UTILES:                                                  ║
║    • "Escribe [texto]" - Escribe texto                    ║
║    • "salir" - Terminar JARVIS                            ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"""
        print(help_text)

    def run(self, voice_mode=False):
        if voice_mode:
            self.voice_mode()
        else:
            self.interactive_mode()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="JARVIS AI Assistant")
    parser.add_argument('--voice', action='store_true', help='Activar modo voz')
    parser.add_argument('--config', type=str, help='Archivo de configuración')
    args = parser.parse_args()
    
    jarvis = Jarvis()
    jarvis.run(voice_mode=args.voice)
