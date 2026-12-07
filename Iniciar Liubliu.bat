@echo off
setlocal EnableExtensions EnableDelayedExpansion
chcp 65001 >nul
cd /d "%~dp0"
title Liubliu

call :buscar_python
if not defined PY (
  echo No encontre Python en esta computadora. Lo voy a instalar ahora, solo esta vez.
  echo Puede tardar unos minutos y quiza Windows te pida permiso.
  echo.
  call :instalar_python
  call :buscar_python
)
if not defined PY (
  echo.
  echo No pude instalar Python automaticamente.
  echo Te abro la pagina de descarga: instalalo marcando "Add Python to PATH"
  echo y luego vuelve a abrir este archivo.
  start "" "https://www.python.org/downloads/"
  pause
  exit /b 1
)

call :revisar_anki

echo.
echo Iniciando Liubliu. Deja esta ventana abierta; cierrala para detenerlo.
rem Todo en un bloque: cmd lo lee completo antes de ejecutarlo, asi una actualizacion
rem de este archivo mientras Liubliu corre no lo rompe.
(
  "%PY%" app.py
  pause
  exit /b 0
)


:buscar_python
set "PY="
for %%C in ("py -3" "python" "python3") do (
  if not defined PY (
    for /f "usebackq delims=" %%P in (`%%~C -c "import sys; print(sys.executable if sys.version_info >= (3, 9) else '')" 2^>nul`) do (
      if exist "%%P" set "PY=%%P"
    )
  )
)
if not defined PY (
  for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python3*" "%ProgramFiles%\Python3*") do (
    if exist "%%~D\python.exe" set "PY=%%~D\python.exe"
  )
)
exit /b 0


:instalar_python
where winget >nul 2>nul
if not errorlevel 1 (
  winget install -e --id Python.Python.3.13 --scope user --silent --accept-package-agreements --accept-source-agreements
  exit /b 0
)
echo Descargando Python desde python.org...
set "INSTALADOR=%TEMP%\python-instalador-liubliu.exe"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ProgressPreference='SilentlyContinue'; Invoke-WebRequest -UseBasicParsing 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe' -OutFile $env:INSTALADOR"
if exist "%INSTALADOR%" (
  echo Instalando Python...
  "%INSTALADOR%" /quiet InstallAllUsers=0 PrependPath=1 Include_launcher=1 Include_test=0
  del "%INSTALADOR%" >nul 2>nul
)
exit /b 0


:revisar_anki
if exist ".sin_anki" exit /b 0
if exist "%APPDATA%\Anki2" exit /b 0
if exist "%LOCALAPPDATA%\Programs\Anki" exit /b 0
if exist "%ProgramFiles%\Anki" exit /b 0
echo.
echo No encontre Anki en esta computadora. Es opcional: sirve para repasar con tarjetas
echo y Liubliu cuenta tus repasos automaticamente.
choice /c SN /n /m "Quieres instalar Anki ahora? [S/N] "
if errorlevel 2 (
  echo No>".sin_anki"
  echo Ok, no te lo vuelvo a preguntar. Si cambias de idea, borra el archivo .sin_anki
  exit /b 0
)
where winget >nul 2>nul
if not errorlevel 1 (
  winget install -e --id Anki.Anki --silent --accept-package-agreements --accept-source-agreements
  echo Anki instalado. Abrelo una vez para crear tu perfil.
) else (
  echo Te abro la pagina de Anki para que lo descargues.
  start "" "https://apps.ankiweb.net"
)
exit /b 0
