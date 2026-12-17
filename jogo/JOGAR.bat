@echo off
title ATeG Tycoon - deixe esta janela aberta
cd /d "%~dp0"
start "" /b cmd /c "timeout /t 2 >nul & start http://localhost:3000"
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 -B servidor.py
) else (
    python -B servidor.py
)
echo.
pause
