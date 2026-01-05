@echo off
echo ================================================
echo   Iniciando Calculadora IP - CIDR y VLSM
echo ================================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python no esta instalado
    pause
    exit /b 1
)

python --version
echo.
python main.py

pause