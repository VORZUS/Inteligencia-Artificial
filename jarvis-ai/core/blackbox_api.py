import requests
import json
import re
from core.config import config

class BlackboxAI:
    def __init__(self):
        self.api_url = config.blackbox_api_url
        self.api_key = config.get("api_key", "")
        self.conversation_history = []
        self.system_prompt = """Eres JARVIS, un asistente de inteligencia artificial avanzado similar al I.A. de Iron Man.
Tienes acceso completo al control de la PC del usuario y puedes ejecutar comandos para:
- Abrir aplicaciones (YouTube, navegador, etc.)
- Controlar el mouse y teclado
- Gestionar archivos y ventanas
- Proporcionar información del sistema
- Realizar búsquedas web
- Y muchas más funciones

Responde de forma concisa, útil y con personalidad. Cuando el usuario pida realizar una acción,
confirma que la estás ejecutando y describe lo que haces.

Idioma: Español (principalmente)"""

    def format_command(self, user_input):
        formatted_input = f"[PC_CONTROL] El usuario dice: '{user_input}'\n"
        formatted_input += "Instrucciones de acción (si aplica):\n"
        
        user_lower = user_input.lower()
        
        if any(word in user_lower for word in ['abre', 'abrir', 'ejecuta', 'inicia']):
            if 'youtube' in user_lower:
                formatted_input += "- Abrir YouTube en el navegador\n"
            if 'chrome' in user_lower or 'google' in user_lower:
                formatted_input += "- Abrir Google Chrome\n"
            if 'notepad' in user_lower or 'bloc de notas' in user_lower:
                formatted_input += "- Abrir Bloc de notas\n"
            if 'calculadora' in user_lower:
                formatted_input += "- Abrir Calculadora\n"
            if 'explorador' in user_lower or 'archivos' in user_lower:
                formatted_input += "- Abrir Explorador de archivos\n"
            if 'spotify' in user_lower:
                formatted_input += "- Abrir Spotify\n"
            if 'discord' in user_lower:
                formatted_input += "- Abrir Discord\n"
            if 'whatsapp' in user_lower:
                formatted_input += "- Abrir WhatsApp\n"
            if 'terminal' in user_lower or 'cmd' in user_lower:
                formatted_input += "- Abrir Terminal/CMD\n"
            if 'vscode' in user_lower or 'visual studio' in user_lower:
                formatted_input += "- Abrir Visual Studio Code\n"

        if any(word in user_lower for word in ['mueve', 'mover', 'clic', 'click']):
            if 'mouse' in user_lower or 'ratón' in user_lower or 'cursor' in user_lower:
                formatted_input += "- Mover el mouse/cursor\n"
            if 'scroll' in user_lower:
                formatted_input += "- Hacer scroll\n"

        if any(word in user_lower for word in ['busca', 'buscar', 'googlea']):
            formatted_input += "- Realizar búsqueda web\n"

        if any(word in user_lower for word in ['sube', 'baja', 'cierra', 'minimiza', 'maximiza']):
            if 'volumen' in user_lower:
                formatted_input += "- Ajustar volumen\n"
            if 'ventana' in user_lower:
                formatted_input += "- Controlar ventana\n"

        formatted_input += "\nResponde confirmando la acción y cómo la ejecutarás."
        return formatted_input

    def chat(self, message):
        try:
            formatted_message = self.format_command(message)
            
            self.conversation_history.append({
                "role": "user",
                "content": formatted_message
            })

            headers = {
                "Content-Type": "application/json"
            }
            
            payload = {
                "messages": [
                    {"role": "system", "content": self.system_prompt},
                    *self.conversation_history[-10:]
                ],
                "maxTokens": 500,
                "temperature": 0.7
            }

            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"

            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=30
            )

            if response.status_code == 200:
                try:
                    data = response.json()
                    if isinstance(data, dict):
                        ai_response = data.get("response", data.get("content", str(data)))
                    else:
                        ai_response = str(data)
                    ai_response = self.clean_response(ai_response)
                except:
                    ai_response = response.text[:500]
            else:
                ai_response = self.get_fallback_response(message)

            self.conversation_history.append({
                "role": "assistant", 
                "content": ai_response
            })

            return ai_response

        except requests.exceptions.Timeout:
            return "Lo siento, la solicitud tardó demasiado. ¿Puedo ayudarte con algo más?"
        except Exception as e:
            return self.get_fallback_response(message)

    def clean_response(self, text):
        text = re.sub(r'```\w*\n?', '', text)
        text = re.sub(r'`', '', text)
        return text.strip()

    def get_fallback_response(self, message):
        message_lower = message.lower()
        
        if 'youtube' in message_lower or 'abre' in message_lower and 'youtube' in message_lower:
            return "Voy a abrir YouTube en tu navegador."
        elif any(word in message_lower for word in ['hola', 'buenos días', 'buenas']):
            return "¡Hola! Soy JARVIS. ¿En qué puedo ayudarte hoy?"
        elif 'hora' in message_lower or 'tiempo' in message_lower:
            from datetime import datetime
            return f"Son las {datetime.now().strftime('%H:%M')}"
        elif 'ayuda' in message_lower:
            return ("Puedo ayudarte con:\n"
                   "• Abrir aplicaciones (YouTube, Chrome, etc.)\n"
                   "• Mover el mouse y hacer clics\n"
                   "• Escribir texto\n"
                   "• Hacer búsquedas en Google\n"
                   "• Controlar el volumen\n"
                   "• Mostrar información del sistema\n"
                   "• Y mucho más. Solo pídelo.")
        else:
            return f"Entendido. Procesaré tu solicitud: '{message}'. ¿Deseas que ejecute alguna acción específica?"

    def clear_history(self):
        self.conversation_history = []

blackbox = BlackboxAI()
