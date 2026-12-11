@echo off
cd /d "%~dp0"
if not exist venv\Scripts\python.exe py -m venv venv || python -m venv venv
if not exist venv\Scripts\python.exe goto failed
venv\Scripts\python.exe -m pip install -r requirements.txt || goto failed
echo.
echo Open http://127.0.0.1:8000 in your browser. Press Ctrl+C to stop.
venv\Scripts\python.exe manage.py runserver
:failed
pause
