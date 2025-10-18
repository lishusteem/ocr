# Complete OCR System Setup
# Installs Romanian language and ensures everything works

param(
    [switch]$SkipRomanian = $false
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "OCR SYSTEM - COMPLETE SETUP" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Function to check if running as admin
function Test-Administrator {
    $user = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($user)
    return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

# Check admin rights
if (-not (Test-Administrator)) {
    Write-Host "[WARNING] Not running as Administrator" -ForegroundColor Yellow
    Write-Host "Some features (Romanian language install) require admin rights." -ForegroundColor Yellow
    Write-Host ""
}

# 1. Check Python packages
Write-Host "[1/4] Checking Python packages..." -ForegroundColor Yellow
$packages = @("pytesseract", "pdf2image", "Pillow", "reportlab")
$missing = @()

foreach ($pkg in $packages) {
    $result = python -c "import $pkg" 2>&1
    if ($LASTEXITCODE -ne 0) {
        $missing += $pkg
        Write-Host "  [MISSING] $pkg" -ForegroundColor Red
    } else {
        Write-Host "  [OK] $pkg" -ForegroundColor Green
    }
}

if ($missing.Count -gt 0) {
    Write-Host ""
    Write-Host "Installing missing packages..." -ForegroundColor Yellow
    pip install -r requirements.txt
    Write-Host "[OK] Packages installed" -ForegroundColor Green
} else {
    Write-Host "[OK] All packages installed" -ForegroundColor Green
}
Write-Host ""

# 2. Check Poppler
Write-Host "[2/4] Checking Poppler..." -ForegroundColor Yellow
$popplerPaths = @(
    "$env:USERPROFILE\poppler\Library\bin",
    "C:\Program Files\poppler\Library\bin"
)

$popplerFound = $false
foreach ($path in $popplerPaths) {
    if (Test-Path $path) {
        Write-Host "  [OK] Found at: $path" -ForegroundColor Green
        $popplerFound = $true
        
        # Add to PATH if not already there
        if ($env:PATH -notlike "*$path*") {
            $env:PATH += ";$path"
            Write-Host "  [OK] Added to current session PATH" -ForegroundColor Green
        }
        break
    }
}

if (-not $popplerFound) {
    Write-Host "  [MISSING] Poppler not found" -ForegroundColor Red
    Write-Host "  Installing Poppler..." -ForegroundColor Yellow
    & .\install_poppler_local.ps1
    Write-Host "[OK] Poppler installed" -ForegroundColor Green
} else {
    Write-Host "[OK] Poppler available" -ForegroundColor Green
}
Write-Host ""

# 3. Check Romanian language
Write-Host "[3/4] Checking Romanian language..." -ForegroundColor Yellow
$tessdataPath = "C:\Program Files\Tesseract-OCR\tessdata"
$ronFile = Join-Path $tessdataPath "ron.traineddata"

if (Test-Path $ronFile) {
    Write-Host "[OK] Romanian language installed" -ForegroundColor Green
} else {
    Write-Host "  [MISSING] Romanian language not found" -ForegroundColor Red
    
    if (-not $SkipRomanian -and (Test-Administrator)) {
        Write-Host "  Installing Romanian language..." -ForegroundColor Yellow
        & .\install_romanian.ps1
    } else {
        Write-Host "  [INFO] To install Romanian, run as Administrator:" -ForegroundColor Yellow
        Write-Host "        .\install_romanian.ps1" -ForegroundColor Gray
    }
}
Write-Host ""

# 4. Test system
Write-Host "[4/4] Testing OCR system..." -ForegroundColor Yellow
python setup_ocr.py | Out-Null
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] OCR system working" -ForegroundColor Green
} else {
    Write-Host "[WARNING] Some tests failed" -ForegroundColor Yellow
}
Write-Host ""

# Display available languages
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Available languages:" -ForegroundColor Cyan
$langs = python -c "import pytesseract; print(','.join(pytesseract.get_languages()))"
Write-Host $langs -ForegroundColor White
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "[SUCCESS] Setup complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the OCR application, run:" -ForegroundColor White
Write-Host "  .\run_ocr.ps1" -ForegroundColor Cyan
Write-Host "  or" -ForegroundColor Gray
Write-Host "  python ocr_gui.py" -ForegroundColor Cyan
Write-Host ""

