@echo off
chcp 65001 >nul
set PYTHONUTF8=1
cd /d "%~dp0"
python --version >nul 2>&1
if errorlevel 1 (
  echo No se encontro Python en este computador.
  echo Instalalo desde https://www.python.org/downloads/ y marca la casilla "Add Python to PATH".
  pause
  exit /b 1
)
echo Abriendo la demo en el navegador. Para cerrarla, vuelve a esta ventana y presiona Ctrl + C.
python -m revisor.servidor
pause
