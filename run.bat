@echo off
echo Starting Flask Chat Application...
echo.
echo Make sure you have:
echo 1. Activated the virtual environment (venv\Scripts\activate)
echo 2. Set your OPENROUTER_API_KEY in the .env file
echo.
cd /d "%~dp0"
call venv\Scripts\activate
python app.py
pause
