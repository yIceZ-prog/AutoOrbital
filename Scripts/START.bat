@echo off
title Agendamento de Refeições - IFFar

echo Verificando se o Python esta instalado...
echo.

python --version >nul 2>&1
if errorlevel 1 (
    py --version >nul 2>&1
    if errorlevel 1 (
        echo Python nao encontrado.
        echo.
        echo O instalador oficial sera aberto.
        echo Marque a opcao "Add Python to PATH".
        echo.

        set PYTHON_INSTALLER=python-installer.exe

        echo Baixando Python...
        powershell -Command "Invoke-WebRequest https://www.python.org/ftp/python/3.12.2/python-3.12.2-amd64.exe -OutFile %PYTHON_INSTALLER%"

        echo Abrindo instalador...
        start %PYTHON_INSTALLER%

        echo.
        echo Depois de instalar o Python, execute este arquivo novamente.
        pause
        exit /b
    )
)

echo Python encontrado!
echo Iniciando programa...
echo.

python main.py

pause