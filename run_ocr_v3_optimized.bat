@echo off
REM Advanced OCR GUI - Version 3 OPTIMIZED
REM With: Lazy Loading + Adaptive DPI + Streaming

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
echo   OCR Tool V3 - OPTIMIZED
echo ========================================
echo.
echo Optimizations:
echo  [ROCKET] Lazy Loading    - 90%% less RAM!
echo  [BRAIN]  Adaptive DPI    - Smart speed boost!
echo  [STREAM] Streaming       - Real-time results!
echo.
echo Starting application...
echo.

python ocr_gui_v3_optimized.py

if errorlevel 1 (
    echo.
    echo [ERROR] Application failed
    echo Run: pip install -r requirements_advanced.txt
    pause
)


