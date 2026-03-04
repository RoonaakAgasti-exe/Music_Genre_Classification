@echo off
echo ========================================
echo Music Genre Classification Setup
echo ========================================
echo.

echo [1/3] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from python.org
    pause
    exit /b 1
)
echo.

echo [2/3] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo [3/3] Creating directories...
if not exist "data\train" mkdir "data\train"
if not exist "data\test" mkdir "data\test"
if not exist "models" mkdir "models"
if not exist "uploads" mkdir "uploads"
if not exist "test_audio" mkdir "test_audio"
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Add your training audio files to data\train\<genre>\ folders
echo 2. Run: python train_model.py
echo 3. Run: python app.py
echo.
echo For more help, see README.md or QUICKSTART.md
echo.
pause
