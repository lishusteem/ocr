# PowerShell Installation Script for Tesseract OCR Setup
# Run this script as Administrator

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Tesseract OCR Setup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if running as administrator
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "⚠️  Warning: Not running as Administrator" -ForegroundColor Yellow
    Write-Host "   Some operations may fail without admin privileges" -ForegroundColor Yellow
    Write-Host ""
}

# Function to check if command exists
function Test-CommandExists {
    param($command)
    $exists = $null -ne (Get-Command $command -ErrorAction SilentlyContinue)
    return $exists
}

# Check Python
Write-Host "Checking Python..." -ForegroundColor Yellow
if (Test-CommandExists python) {
    $pythonVersion = python --version
    Write-Host "✓ $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Python not found" -ForegroundColor Red
    Write-Host "  Please install Python from https://www.python.org/" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Check/Install Chocolatey
Write-Host "Checking Chocolatey..." -ForegroundColor Yellow
if (Test-CommandExists choco) {
    Write-Host "✓ Chocolatey is installed" -ForegroundColor Green
} else {
    Write-Host "✗ Chocolatey not found" -ForegroundColor Yellow
    $install = Read-Host "Would you like to install Chocolatey? (y/n)"
    if ($install -eq 'y') {
        Write-Host "Installing Chocolatey..." -ForegroundColor Yellow
        Set-ExecutionPolicy Bypass -Scope Process -Force
        [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
        Invoke-Expression ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
        refreshenv
    }
}
Write-Host ""

# Check/Install Tesseract
Write-Host "Checking Tesseract OCR..." -ForegroundColor Yellow
if (Test-CommandExists tesseract) {
    $tesseractVersion = tesseract --version 2>&1 | Select-Object -First 1
    Write-Host "✓ $tesseractVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Tesseract not found" -ForegroundColor Yellow
    
    if (Test-CommandExists choco) {
        $install = Read-Host "Would you like to install Tesseract via Chocolatey? (y/n)"
        if ($install -eq 'y') {
            Write-Host "Installing Tesseract..." -ForegroundColor Yellow
            choco install tesseract -y
            refreshenv
        }
    } else {
        Write-Host "  Please download and install from:" -ForegroundColor Yellow
        Write-Host "  https://github.com/UB-Mannheim/tesseract/wiki" -ForegroundColor Cyan
    }
}
Write-Host ""

# Install Python packages
Write-Host "Installing Python packages..." -ForegroundColor Yellow
try {
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
    Write-Host "✓ Python packages installed" -ForegroundColor Green
} catch {
    Write-Host "✗ Failed to install Python packages" -ForegroundColor Red
    Write-Host "  Error: $_" -ForegroundColor Red
}
Write-Host ""

# Check Poppler
Write-Host "Checking Poppler (for PDF support)..." -ForegroundColor Yellow
$popplerPath = "C:\Program Files\poppler\Library\bin"
if (Test-Path $popplerPath) {
    Write-Host "✓ Poppler found at $popplerPath" -ForegroundColor Green
} else {
    Write-Host "✗ Poppler not found" -ForegroundColor Yellow
    Write-Host "  Poppler is required for PDF processing" -ForegroundColor Yellow
    Write-Host "  Download from: https://github.com/oschwartz10612/poppler-windows/releases" -ForegroundColor Cyan
    Write-Host "  Extract to: C:\Program Files\poppler" -ForegroundColor Cyan
    Write-Host "  Add to PATH: C:\Program Files\poppler\Library\bin" -ForegroundColor Cyan
}
Write-Host ""

# Summary
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Summary" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Close and reopen your terminal/IDE" -ForegroundColor White
Write-Host "2. Run: python test_ocr_image.py" -ForegroundColor White
Write-Host "3. Run: python test_ocr_pdf.py" -ForegroundColor White
Write-Host "4. Or launch GUI: python ocr_gui.py" -ForegroundColor White
Write-Host ""
Write-Host "For detailed instructions, see: TESSERACT_SETUP.md" -ForegroundColor Cyan
Write-Host ""

