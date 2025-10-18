@echo off
REM Install Romanian language for Tesseract
REM Run as Administrator

echo Installing Romanian language for Tesseract...
echo.

set "TESSDATA=C:\Program Files\Tesseract-OCR\tessdata"
set "SOURCE=%~dp0ron.traineddata"

if not exist "%SOURCE%" (
    echo [ERROR] ron.traineddata not found in current directory
    echo Please download it first by running: download_romanian.bat
    pause
    exit /b 1
)

if not exist "%TESSDATA%" (
    echo [ERROR] Tesseract not found at: %TESSDATA%
    echo Please install Tesseract OCR first
    pause
    exit /b 1
)

echo Copying Romanian language file...
copy /Y "%SOURCE%" "%TESSDATA%\ron.traineddata"

if errorlevel 1 (
    echo.
    echo [ERROR] Failed to copy file
    echo Make sure you run this script as Administrator
    echo Right-click and select "Run as administrator"
    pause
    exit /b 1
)

echo.
echo [SUCCESS] Romanian language installed!
echo Location: %TESSDATA%\ron.traineddata
echo.
pause

