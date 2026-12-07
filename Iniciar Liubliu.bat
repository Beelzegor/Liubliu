@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (set PY=py) else (set PY=python)
%PY% --version >nul 2>nul
if errorlevel 1 (
  echo Python no esta instalado. Descargalo en https://www.python.org/downloads/ y marca Add Python to PATH.
  pause
  exit /b 1
)
%PY% -c "import yt_dlp" >nul 2>nul
if errorlevel 1 (
  echo Instalando yt-dlp por unica vez...
  %PY% -m pip install yt-dlp
)
echo Iniciando Liubliu. Cierra esta ventana para detenerlo.
%PY% app.py
pause
