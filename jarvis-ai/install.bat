@echo off
echo ========================================
echo    JARVIS AI - Instalador para Windows
echo ========================================
echo.

echo [1/3] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado.
    echo Descargalo de: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo OK - Python detectado

echo.
echo [2/3] Creando entorno virtual...
python -m venv venv
if errorlevel 1 (
    echo ERROR: No se pudo crear el entorno virtual
    pause
    exit /b 1
)
echo OK - Entorno virtual creado

echo.
echo [3/3] Instalando dependencias...
call venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Fallo la instalacion de dependencias
    pause
    exit /b 1
)
echo OK - Dependencias instaladas

echo.
echo ========================================
echo    Instalacion completada!
echo ========================================
echo.
echo Para ejecutar JARVIS:
echo.
echo   Modo Consola:
echo     venv\Scripts\python jarvis.py
echo.
echo   Modo Grafico:
echo     venv\Scripts\python jarvis_gui.py
echo.
echo   Modo Voz:
echo     venv\Scripts\python jarvis.py --voice
echo.
pause
