# Install Poppler for Windows (User Directory)
$ErrorActionPreference = "Stop"

Write-Host "Installing Poppler for Windows..." -ForegroundColor Cyan
Write-Host ""

# Download Poppler
$url = "https://github.com/oschwartz10612/poppler-windows/releases/download/v24.08.0-0/Release-24.08.0-0.zip"
$zipPath = Join-Path $env:TEMP "poppler.zip"
$extractPath = Join-Path $env:TEMP "poppler_extract"
$destPath = Join-Path $env:USERPROFILE "poppler"

try {
    # Download
    Write-Host "Step 1: Downloading Poppler..." -ForegroundColor Yellow
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri $url -OutFile $zipPath -UseBasicParsing
    Write-Host "Download complete" -ForegroundColor Green
    Write-Host ""
    
    # Extract to temp
    Write-Host "Step 2: Extracting archive..." -ForegroundColor Yellow
    if (Test-Path $extractPath) {
        Remove-Item $extractPath -Recurse -Force
    }
    Expand-Archive -Path $zipPath -DestinationPath $extractPath -Force
    Write-Host "Extraction complete" -ForegroundColor Green
    Write-Host ""
    
    # Move to user profile
    Write-Host "Step 3: Installing to user directory..." -ForegroundColor Yellow
    if (Test-Path $destPath) {
        Remove-Item $destPath -Recurse -Force
    }
    
    # Find the extracted folder
    $extractedFolder = Get-ChildItem $extractPath -Directory | Select-Object -First 1
    Move-Item $extractedFolder.FullName $destPath
    Write-Host "Installed to: $destPath" -ForegroundColor Green
    Write-Host ""
    
    # Add to USER PATH
    Write-Host "Step 4: Adding to user PATH..." -ForegroundColor Yellow
    $popplerBin = "$destPath\Library\bin"
    $currentPath = [Environment]::GetEnvironmentVariable("Path", [System.EnvironmentVariableTarget]::User)
    
    if ($currentPath -notlike "*$popplerBin*") {
        if ($currentPath) {
            $newPath = $currentPath + ";$popplerBin"
        } else {
            $newPath = $popplerBin
        }
        [Environment]::SetEnvironmentVariable("Path", $newPath, [System.EnvironmentVariableTarget]::User)
        Write-Host "Added to PATH: $popplerBin" -ForegroundColor Green
    } else {
        Write-Host "Already in PATH" -ForegroundColor Green
    }
    Write-Host ""
    
    # Update current session PATH
    $env:Path = $env:Path + ";$popplerBin"
    
    # Cleanup
    Write-Host "Step 5: Cleaning up..." -ForegroundColor Yellow
    Remove-Item $zipPath -Force -ErrorAction SilentlyContinue
    Remove-Item $extractPath -Recurse -Force -ErrorAction SilentlyContinue
    Write-Host "Cleanup complete" -ForegroundColor Green
    Write-Host ""
    
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "Poppler installation complete!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Installed to: $destPath" -ForegroundColor White
    Write-Host "Binary path: $popplerBin" -ForegroundColor White
    Write-Host ""
    Write-Host "The PATH has been updated for your current session." -ForegroundColor Yellow
    Write-Host "For new terminals, restart them to pick up the change." -ForegroundColor Yellow
    
} catch {
    Write-Host ""
    Write-Host "Installation failed: $_" -ForegroundColor Red
    Write-Host ""
    exit 1
}

