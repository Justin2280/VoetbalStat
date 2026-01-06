@echo off
REM ============================================================
REM VoetbalStat Build Script
REM ============================================================
REM Dit script bouwt de VoetbalStat executable in C:\Temp
REM om Windows Defender blokkering te vermijden.
REM
REM Gebruik: .\build_simple.bat
REM Vereist: Admin mode aanbevolen (maar niet altijd nodig)
REM
REM Output:
REM   - dist\VoetbalStat\ (folder met exe en dependencies)
REM   - dist\VoetbalStat_v1.0.0_Windows.zip (distributie bestand)
REM ============================================================

echo Building VoetbalStat to C:\Temp...
cd /d "%~dp0"

REM Create temp build directory
if not exist "C:\Temp\voetbal_build" mkdir "C:\Temp\voetbal_build"

REM Copy necessary files
xcopy /Y /Q "*.py" "C:\Temp\voetbal_build\"
xcopy /Y /Q "voetbalstat.spec" "C:\Temp\voetbal_build\"
xcopy /Y /Q "version_info.txt" "C:\Temp\voetbal_build\" 2>nul

REM Build from temp location
cd /d "C:\Temp\voetbal_build"
pyinstaller --noconfirm --distpath "C:\Temp\voetbal_dist" --workpath "C:\Temp\voetbal_work" voetbalstat.spec

if exist "C:\Temp\voetbal_dist\VoetbalStat" (
    echo.
    echo Build successful!
    echo Location: C:\Temp\voetbal_dist\VoetbalStat
    
    REM Copy back to project
    if not exist "%~dp0dist" mkdir "%~dp0dist"
    xcopy /E /I /Y "C:\Temp\voetbal_dist\VoetbalStat" "%~dp0dist\VoetbalStat\"
    
    echo Copied to: %~dp0dist\VoetbalStat
) else (
    echo Build failed!
)

pause

