# Tesseract OCR Setup Guide for Windows

## Prerequisites Installation

### 1. Install Tesseract OCR

**Option A: Using Installer (Recommended)**
1. Download the latest Tesseract installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (e.g., `tesseract-ocr-w64-setup-5.3.3.20231005.exe`)
3. During installation:
   - Install to default location: `C:\Program Files\Tesseract-OCR`
   - Make sure to check "Add to PATH" option
   - Install additional language packs if needed (English is included by default)

4. Verify installation by opening PowerShell and running:
   ```powershell
   tesseract --version
   ```

**Option B: Using Chocolatey**
```powershell
choco install tesseract
```

### 2. Install Poppler (Required for PDF processing)

**Option A: Manual Installation**
1. Download Poppler for Windows: https://github.com/oschwartz10612/poppler-windows/releases
2. Extract to `C:\Program Files\poppler` (or any location)
3. Add to PATH:
   - Right-click "This PC" → Properties → Advanced System Settings
   - Click "Environment Variables"
   - Under "System Variables", find "Path" and click "Edit"
   - Add: `C:\Program Files\poppler\Library\bin`

**Option B: Using Conda**
```powershell
conda install -c conda-forge poppler
```

### 3. Install Python Dependencies

```powershell
pip install pytesseract pdf2image Pillow PyPDF2
```

## Configuration

If Tesseract is not in your PATH, you'll need to specify the path in your Python scripts:

```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

## Testing Your Setup

Run the test scripts provided:
- `test_ocr_image.py` - Test with images
- `test_ocr_pdf.py` - Test with PDF files
- `ocr_gui.py` - Simple GUI for OCR

## Troubleshooting

### Common Issues

1. **"tesseract is not recognized"**
   - Make sure Tesseract is added to PATH
   - Restart your terminal/IDE after installation

2. **"Unable to get page count. Is poppler installed?"**
   - Install Poppler and add to PATH
   - Restart terminal after adding to PATH

3. **TesseractNotFoundError**
   - Set the tesseract_cmd path explicitly in your Python code

4. **Poor OCR Quality**
   - Ensure good image quality (300 DPI recommended)
   - Try preprocessing (grayscale, denoising, thresholding)
   - Install additional language packs if needed

## Supported Languages

To list installed languages:
```powershell
tesseract --list-langs
```

To install more languages:
- Download `.traineddata` files from: https://github.com/tesseract-ocr/tessdata
- Place them in: `C:\Program Files\Tesseract-OCR\tessdata\`

## Additional Resources

- Tesseract Documentation: https://tesseract-ocr.github.io/
- GitHub Repository: https://github.com/tesseract-ocr/tesseract
- Language Data: https://github.com/tesseract-ocr/tessdata

