# JARVIS AI Assistant

Asistente de IA tipo JARVIS con integración de Blackbox AI para controlar tu PC con Windows 11.

## Características

- 🎤 **Control por Voz**: Controla tu PC hablando directamente
- 🖱️ **Control de Mouse**: Mueve el cursor, haz clics, scroll
- ⌨️ **Control de Teclado**: Escribe texto, atajos de teclado
- 📱 **Abrir Aplicaciones**: YouTube, Chrome, Spotify, Discord, etc.
- 🔍 **Búsquedas Web**: Google y YouTube
- 💻 **Información del Sistema**: CPU, RAM, Disco, Red
- 🌐 **GUI Interactiva**: Interfaz gráfica con botones rápidos
- 🤖 **Blackbox AI**: Conversación inteligente

## Instalación

```bash
# Clonar o descargar el proyecto
cd jarvis-ai

# Crear entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate  # Windows

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

### Modo Consola (Texto)
```bash
python jarvis.py
```

### Modo Voz
```bash
python jarvis.py --voice
```

### Interfaz Gráfica
```bash
python jarvis_gui.py
```

## Comandos Disponibles

### Abrir Aplicaciones
- `"Abre YouTube"` - Abre YouTube en el navegador
- `"Abre Chrome"` - Abre Google Chrome
- `"Abre Calculadora"` - Abre la calculadora
- `"Abre Discord"` - Abre Discord
- `"Abre Spotify"` - Abre Spotify
- `"Abre bloc de notas"` - Abre editor de texto
- `"Abre terminal"` - Abre CMD/PowerShell
- `"Abre VSCode"` - Abre Visual Studio Code
- `"Abre archivos"` - Abre Explorador de archivos

### Control de Mouse
- `"Mueve arriba/abajo/izquierda/derecha"` - Mueve el cursor
- `"clic"` - Clic izquierdo
- `"doble clic"` - Doble clic
- `"clic derecho"` - Menú contextual
- `"scroll arriba/abajo"` - Scroll en la página

### Búsquedas
- `"Busca [tema]"` - Busca en Google
- `"Busca en YouTube [video]"` - Busca en YouTube

### Sistema
- `"Estado del sistema"` - Muestra información del PC
- `"Sube volumen"` - Sube el volumen
- `"Baja volumen"` - Baja el volumen
- `"Silencia"` - Mute del sonido

### Ventanas
- `"Cierra ventana"` - Cierra la ventana activa (Alt+F4)
- `"Minimiza ventana"` - Minimiza la ventana
- `"Maximiza ventana"` - Maximiza la ventana

### Escritura
- `"Escribe [texto]"` - Escribe texto automáticamente

## Requisitos

- Windows 11 (o Windows 10)
- Python 3.8+
- Micrófono (para modo voz)
- Acceso a Internet (para Blackbox AI)

## Estructura del Proyecto

```
jarvis-ai/
├── jarvis.py           # Archivo principal (consola)
├── jarvis_gui.py       # Interfaz gráfica
├── requirements.txt    # Dependencias Python
├── config.json         # Configuración del usuario
├── core/
│   ├── config.py       # Gestión de configuración
│   ├── blackbox_api.py # Integración con Blackbox AI
│   └── action_executor.py # Ejecución de acciones
├── modules/
│   ├── app_control.py      # Control de aplicaciones
│   ├── mouse_control.py    # Control del mouse
│   ├── keyboard_control.py # Control del teclado
│   ├── system_control.py   # Información del sistema
│   ├── voice_control.py    # Reconocimiento de voz
│   └── command_parser.py   # Análisis de comandos
└── gui/                # Recursos de la GUI
```

## API de Blackbox AI

El asistente usa la API de Blackbox.ai para proporcionar respuestas inteligentes. Si tienes una API key, configúrala en `config.json`:

```json
{
  "api_key": "tu-api-key-aqui"
}
```

Sin API key, el asistente funciona con comandos predefinidos.

## Notas

- Los comandos de voz requieren microphone y conexión a internet para Google Speech Recognition
- El control de mouse/teclado usa `pyautogui`
- Algunas funciones requieren permisos de administrador
- La palabra de activación por defecto es "jarvis"

## Troubleshooting

### Error de microphone
```bash
# Instalar PyAudio en Windows
pip install pipwin
pipwin install pyaudio
```

### Mouse no funciona
- Verificar que no haya conflictos con otros programas de control
- Mover el mouse a una esquina activa el failsafe de pyautogui

### Blackbox API no responde
- Verificar conexión a internet
- La API puede tener rate limits
- El asistente funciona en modo offline con comandos básicos
