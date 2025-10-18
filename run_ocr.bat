@echo off
REM OCR GUI Launcher (Batch version)
REM Simple double-click launcher

cd /d "%~dp0"

REM Setup Poppler PATH
set "POPPLER1=%USERPROFILE%\poppler\Library\bin"
set "POPPLER2=C:\Program Files\poppler\Library\bin"

if exist "%POPPLER1%" (
    set "PATH=%PATH%;%POPPLER1%"
) else if exist "%POPPLER2%" (
    set "PATH=%PATH%;%POPPLER2%"
)

echo Starting OCR Application...
python ocr_gui.py

if errorlevel 1 (
    echo.
    echo [ERROR] Application failed to start
    echo Run setup_complete.ps1 to fix issues
    pause
)

