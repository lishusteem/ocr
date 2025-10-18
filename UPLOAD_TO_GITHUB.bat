@echo off
REM ========================================
REM Upload OCR Project to GitHub
REM Repository: https://github.com/lishusteem/ocr.git
REM ========================================

echo.
echo ========================================
echo  OCR Project - GitHub Upload Script
echo ========================================
echo.

REM Check if Git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Git is not installed!
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo [OK] Git is installed
echo.

REM Step 1: Initialize Git repository
echo Step 1: Initializing Git repository...
if not exist .git (
    git init
    echo [OK] Git repository initialized
) else (
    echo [INFO] Git repository already initialized
)
echo.

REM Step 2: Configure Git (if not configured)
echo Step 2: Checking Git configuration...
git config user.name >nul 2>&1
if errorlevel 1 (
    echo [INFO] Git user not configured yet
    echo Please enter your GitHub username:
    set /p USERNAME="Username: "
    git config --global user.name "!USERNAME!"
    
    echo Please enter your GitHub email:
    set /p EMAIL="Email: "
    git config --global user.email "!EMAIL!"
    echo [OK] Git configured
) else (
    for /f "tokens=*" %%a in ('git config user.name') do set CURRENT_USER=%%a
    echo [INFO] Git already configured as: !CURRENT_USER!
)
echo.

REM Step 3: Add files to Git
echo Step 3: Adding files to Git...
echo.
echo [INFO] Files that will be included:
git add .
git status --short
echo.
echo [WARNING] Please check the list above!
echo - Make sure NO large .dll or .exe files are listed
echo - Make sure NO __pycache__ folders are listed
echo.
set /p CONTINUE="Continue with commit? (Y/N): "
if /i not "%CONTINUE%"=="Y" (
    echo Upload cancelled.
    pause
    exit /b 0
)
echo.

REM Step 4: Create initial commit
echo Step 4: Creating initial commit...
git commit -m "Initial commit: Advanced OCR System V3 with Romanian support"
if errorlevel 1 (
    echo [ERROR] Commit failed!
    pause
    exit /b 1
)
echo [OK] Commit created
echo.

REM Step 5: Add remote repository
echo Step 5: Connecting to GitHub repository...
git remote remove origin >nul 2>&1
git remote add origin https://github.com/lishusteem/ocr.git
if errorlevel 1 (
    echo [ERROR] Failed to add remote repository!
    pause
    exit /b 1
)
echo [OK] Connected to: https://github.com/lishusteem/ocr.git
echo.

REM Step 6: Set main branch
echo Step 6: Setting main branch...
git branch -M main
echo [OK] Branch set to 'main'
echo.

REM Step 7: Push to GitHub
echo Step 7: Uploading to GitHub...
echo.
echo [INFO] You will be asked for GitHub credentials:
echo - Username: lishusteem
echo - Password: Use your Personal Access Token (NOT your GitHub password)
echo.
echo If you don't have a token:
echo 1. Go to: https://github.com/settings/tokens
echo 2. Generate new token (classic)
echo 3. Select 'repo' scope
echo 4. Copy and use as password
echo.
pause
echo.
git push -u origin main
if errorlevel 1 (
    echo.
    echo [ERROR] Push failed!
    echo.
    echo Common solutions:
    echo 1. Make sure you used Personal Access Token as password
    echo 2. Check your internet connection
    echo 3. Verify repository URL is correct
    pause
    exit /b 1
)
echo.
echo ========================================
echo  SUCCESS! Project uploaded to GitHub!
echo ========================================
echo.
echo Repository: https://github.com/lishusteem/ocr
echo.
echo Next steps:
echo 1. Visit your repository to verify upload
echo 2. Add topics: ocr, tesseract, romanian, pdf-processing, python
echo 3. Add description in repository settings
echo.
pause

