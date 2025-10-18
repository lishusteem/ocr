# OCR GUI Launcher
# Ensures proper environment and launches the GUI

$ErrorActionPreference = "Stop"

Write-Host "Starting OCR Application..." -ForegroundColor Cyan

# Change to script directory
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptPath

# Setup Poppler PATH
$popplerPaths = @(
    "$env:USERPROFILE\poppler\Library\bin",
    "C:\Program Files\poppler\Library\bin"
)

foreach ($path in $popplerPaths) {
    if (Test-Path $path) {
        if ($env:PATH -notlike "*$path*") {
            $env:PATH += ";$path"
        }
        break
    }
}

# Launch GUI
python ocr_gui.py

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[ERROR] Application failed to start" -ForegroundColor Red
    Write-Host "Run setup_complete.ps1 to fix issues" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
}

