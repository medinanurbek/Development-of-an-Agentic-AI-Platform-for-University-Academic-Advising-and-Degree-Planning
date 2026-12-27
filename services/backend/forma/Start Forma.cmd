@echo off
cd /d "%~dp0"
set "PYTHON=%LOCALAPPDATA%\FormaPA2\venv\Scripts\python.exe"
curl.exe -fsS --max-time 2 http://127.0.0.1:18785/auth.js >nul 2>nul
if not errorlevel 1 (
  start "" "http://127.0.0.1:18785/"
  exit /b
)
if not exist "%PYTHON%" (
  py -3.14 -m venv "%LOCALAPPDATA%\FormaPA2\venv" || goto fail
)
"%PYTHON%" -c "import app, uvicorn" 2>nul || "%PYTHON%" -m pip install -r requirements.txt || goto fail
"%PYTHON%" start.py
if not errorlevel 1 exit /b
:fail
pause
