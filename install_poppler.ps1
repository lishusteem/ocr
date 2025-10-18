# Install Poppler for Windows
$ErrorActionPreference = "Stop"

Write-Host "Installing Poppler for Windows..." -ForegroundColor Cyan
Write-Host ""

# Download Poppler
$url = "https://github.com/oschwartz10612/poppler-windows/releases/download/v24.08.0-0/Release-24.08.0-0.zip"
$zipPath = Join-Path $env:TEMP "poppler.zip"
$extractPath = Join-Path $env:TEMP "poppler_extract"
$destPath = "C:\Program Files\poppler"

try {
    # Download
    Write-Host "Step 1: Downloading Poppler..." -ForegroundColor Yellow
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri $url -OutFile $zipPath -UseBasicParsing
    Write-Host "✓ Download complete" -ForegroundColor Green
    Write-Host ""
    
    # Extract to temp
    Write-Host "Step 2: Extracting archive..." -ForegroundColor Yellow
    if (Test-Path $extractPath) {
        Remove-Item $extractPath -Recurse -Force
    }
    Expand-Archive -Path $zipPath -DestinationPath $extractPath -Force
    Write-Host "✓ Extraction complete" -ForegroundColor Green
    Write-Host ""
    
    # Move to Program Files
    Write-Host "Step 3: Installing to Program Files..." -ForegroundColor Yellow
    if (Test-Path $destPath) {
        Remove-Item $destPath -Recurse -Force
    }
    
    # Find the extracted folder (it might be in a subfolder)
    $extractedFolder = Get-ChildItem $extractPath -Directory | Select-Object -First 1
    Move-Item $extractedFolder.FullName $destPath
    Write-Host "✓ Installed to: $destPath" -ForegroundColor Green
    Write-Host ""
    
    # Add to PATH
    Write-Host "Step 4: Adding to system PATH..." -ForegroundColor Yellow
    $popplerBin = "$destPath\Library\bin"
    $currentPath = [Environment]::GetEnvironmentVariable("Path", [System.EnvironmentVariableTarget]::Machine)
    
    if ($currentPath -notlike "*$popplerBin*") {
        $newPath = $currentPath + ";$popplerBin"
        [Environment]::SetEnvironmentVariable("Path", $newPath, [System.EnvironmentVariableTarget]::Machine)
        Write-Host "✓ Added to PATH: $popplerBin" -ForegroundColor Green
    } else {
        Write-Host "✓ Already in PATH" -ForegroundColor Green
    }
    Write-Host ""
    
    # Update current session PATH
    $env:Path = $env:Path + ";$popplerBin"
    
    # Cleanup
    Write-Host "Step 5: Cleaning up..." -ForegroundColor Yellow
    Remove-Item $zipPath -Force
    Remove-Item $extractPath -Recurse -Force
    Write-Host "✓ Cleanup complete" -ForegroundColor Green
    Write-Host ""
    
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "✓ Poppler installation complete!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "You can now use PDF processing in the OCR application." -ForegroundColor White
    Write-Host "Note: You may need to restart your terminal/IDE for PATH changes to take effect." -ForegroundColor Yellow
    
} catch {
    Write-Host ""
    Write-Host "✗ Installation failed: $_" -ForegroundColor Red
    Write-Host ""
    exit 1
}

