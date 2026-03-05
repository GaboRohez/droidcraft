@echo off
REM DroidCraft - Quick Setup (Windows)
REM This script installs dependencies and runs the generator

echo ==================================================
echo   DroidCraft - Android Code Generator
echo   Crafting Android Features Like a Pro
echo ==================================================
echo.

REM Check Python version
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Python is not installed. Please install Python 3.7+ first.
    pause
    exit /b 1
)

echo - Python detected

REM Check pip
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X pip is not installed. Please install pip first.
    pause
    exit /b 1
)

echo - pip detected

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

if %errorlevel% equ 0 (
    echo.
    echo ==================================================
    echo   Setup completed successfully!
    echo ==================================================
    echo.
    echo To run DroidCraft, use:
    echo   python droidcraft.py
    echo.
) else (
    echo.
    echo X Failed to install dependencies.
    echo Try manually: pip install questionary
    pause
    exit /b 1
)

pause
