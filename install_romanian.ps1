# Install Romanian Language for Tesseract OCR
# Run as Administrator

$ErrorActionPreference = "Stop"

Write-Host "Installing Romanian language for Tesseract..." -ForegroundColor Cyan
Write-Host ""

$url = "https://github.com/tesseract-ocr/tessdata/raw/main/ron.traineddata"
$tempFile = Join-Path $env:TEMP "ron.traineddata"
$tessdataPath = "C:\Program Files\Tesseract-OCR\tessdata"
$destFile = Join-Path $tessdataPath "ron.traineddata"

try {
    # Check if Tesseract is installed
    if (-not (Test-Path $tessdataPath)) {
        Write-Host "[ERROR] Tesseract not found at: $tessdataPath" -ForegroundColor Red
        Write-Host "Please install Tesseract OCR first." -ForegroundColor Yellow
        exit 1
    }
    
    # Check if Romanian is already installed
    if (Test-Path $destFile) {
        Write-Host "[INFO] Romanian language already installed!" -ForegroundColor Green
        Write-Host "Location: $destFile" -ForegroundColor Gray
        exit 0
    }
    
    # Download Romanian language file
    Write-Host "[1/2] Downloading Romanian language file..." -ForegroundColor Yellow
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri $url -OutFile $tempFile -UseBasicParsing
    Write-Host "[OK] Downloaded: $tempFile" -ForegroundColor Green
    
    # Copy to Tesseract directory
    Write-Host "[2/2] Installing to Tesseract..." -ForegroundColor Yellow
    Copy-Item $tempFile $destFile -Force
    Write-Host "[OK] Installed: $destFile" -ForegroundColor Green
    
    # Cleanup
    Remove-Item $tempFile -Force -ErrorAction SilentlyContinue
    
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "[SUCCESS] Romanian language installed!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "You can now use 'ron' as the language code in OCR applications." -ForegroundColor White
    
} catch {
    Write-Host ""
    Write-Host "[ERROR] Installation failed: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "This script requires Administrator privileges." -ForegroundColor Yellow
    Write-Host "Right-click and select 'Run as Administrator'" -ForegroundColor Yellow
    exit 1
}

