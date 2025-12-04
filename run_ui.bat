@echo off
REM Launch the Git Documentation Agent Web UI (Windows)

echo Starting Git Documentation Agent Web UI...
echo.

REM Check if .env exists
if not exist .env (
    echo Error: .env file not found
    echo Please create a .env file with your GEMINI_API_KEY
    echo.
    echo Example:
    echo   echo GEMINI_API_KEY=your_key_here ^> .env
    pause
    exit /b 1
)

echo Starting web interface...
echo.
echo The UI will open in your browser at: http://localhost:7860
echo.
python app.py
pause

