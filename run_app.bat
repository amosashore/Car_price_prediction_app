@echo off
echo ========================================
echo   Car Price Prediction App Launcher
echo ========================================
echo.

cd /d "%~dp0"

if exist ".venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call .venv\Scripts\activate.bat
) else (
    echo No virtual environment found. Using system Python...
)

echo.
echo Starting Streamlit app...
echo.
echo The app will open in your default browser.
echo Press Ctrl+C to stop the server.
echo.

streamlit run app.py

pause
