@echo off
title ATeG Tycoon - deixe esta janela aberta
cd /d "%~dp0"
start "" /b cmd /c "timeout /t 2 >nul & start http://localhost:3000"
python -B servidor.py
echo.
pause
