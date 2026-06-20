@echo off
REM PRODIGY_FD_01 - Windows Setup Script
REM Run this script first on Windows to set up the project

echo.
echo ========================================
echo PRODIGY_FD_01 - Windows Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Checking Python installation...
python --version

REM Create virtual environment
echo.
echo [2/5] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists
) else (
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo.
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Upgrade pip
echo.
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip -q

REM Install dependencies
echo.
echo [5/5] Installing dependencies...
pip install -r requirements.txt -q
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Create instance directory
if not exist instance (
    echo Creating instance directory...
    mkdir instance
)

echo.
echo ========================================
echo SETUP COMPLETE!
echo ========================================
echo.
echo To start the application, run:
echo   python app.py
echo.
echo Then open in browser: http://localhost:5000
echo.
pause
