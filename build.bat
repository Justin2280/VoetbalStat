@echo off
REM VoetbalStat Build Script voor Windows
echo.
echo ============================================================
echo VoetbalStat Build Batch Script
echo ============================================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python niet gevonden!
    echo         Installeer Python 3.8 of hoger
    pause
    exit /b 1
)

REM Run build script
echo [INFO] Building VoetbalStat.exe...
echo.
python build.py

if errorlevel 1 (
    echo.
    echo [ERROR] Build gefaald!
    pause
    exit /b 1
)

echo.
echo [SUCCESS] Build voltooid!
echo           Zie dist\ folder voor de executable
echo.
pause



