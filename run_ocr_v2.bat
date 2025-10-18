@echo off
REM Advanced OCR GUI Launcher - Version 2
REM Multiple strategies for best OCR quality

cd /d "%~dp0"

REM Setup Poppler PATH
set "POPPLER1=%USERPROFILE%\poppler\Library\bin"
set "POPPLER2=C:\Program Files\poppler\Library\bin"

if exist "%POPPLER1%" (
    set "PATH=%PATH%;%POPPLER1%"
) else if exist "%POPPLER2%" (
    set "PATH=%PATH%;%POPPLER2%"
)

echo ========================================
echo   Advanced OCR Tool - Version 2
echo ========================================
echo.
echo Starting application...
echo.
python ocr_gui_v2.py

if errorlevel 1 (
    echo.
    echo [ERROR] Application failed to start
    echo.
    echo Possible issues:
    echo - Missing opencv-python: pip install opencv-python
    echo - Run: pip install -r requirements.txt
    echo.
    pause
)

