@echo off
echo ========================================
echo   Portfolio Analyzer v2 - Avvio
echo ========================================
echo.

if not exist venv (
    echo Creazione virtual environment...
    py -3.12 -m venv venv
)

call venv\Scripts\activate.bat

if not exist requirements.txt (
    echo requirements.txt non trovato!
    pause
    exit
)

echo Installazione/aggiornamento dipendenze...
pip install -r requirements.txt

echo.
echo Avvio applicazione...
streamlit run app\main.py

pause