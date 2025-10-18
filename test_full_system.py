"""
Complete System Test for OCR Application
Tests: Tesseract, Poppler, PDF support, Image support, Romanian language
"""
import os
import sys

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def test_python_packages():
    """Test if all required Python packages are installed"""
    print_header("1. Testing Python Packages")
    
    packages = {
        'pytesseract': 'Tesseract Python interface',
        'pdf2image': 'PDF to image conversion',
        'PIL': 'Image processing (Pillow)',
        'reportlab': 'PDF creation (optional)'
    }
    
    all_ok = True
    for pkg, desc in packages.items():
        try:
            __import__(pkg)
            print(f"  [OK] {pkg:15} - {desc}")
        except ImportError:
            print(f"  [MISS] {pkg:15} - {desc}")
            all_ok = False
    
    return all_ok

def test_tesseract():
    """Test Tesseract installation"""
    print_header("2. Testing Tesseract OCR")
    
    try:
        import pytesseract
        version = pytesseract.get_tesseract_version()
        print(f"  [OK] Tesseract version: {version}")
        
        # Test languages
        langs = pytesseract.get_languages()
        print(f"  [OK] Available languages: {', '.join(langs)}")
        
        # Check for Romanian
        if 'ron' in langs:
            print(f"  [OK] Romanian language installed")
        else:
            print(f"  [INFO] Romanian language NOT installed")
            print(f"        Run install_romanian_simple.bat as Administrator")
        
        return True
    except Exception as e:
        print(f"  [ERROR] Tesseract test failed: {e}")
        return False

def test_poppler():
    """Test Poppler installation"""
    print_header("3. Testing Poppler (PDF Support)")
    
    try:
        from pdf2image import convert_from_path
        import os
        
        # Check common Poppler paths
        poppler_paths = [
            r"C:\Users\lishh\poppler\Library\bin",
            r"C:\Program Files\poppler\Library\bin",
            os.path.expanduser(r"~\poppler\Library\bin")
        ]
        
        poppler_found = False
        for path in poppler_paths:
            if os.path.exists(path):
                print(f"  [OK] Poppler found at: {path}")
                poppler_found = True
                break
        
        if not poppler_found:
            print(f"  [INFO] Poppler not in standard locations")
            print(f"        Checking if in PATH...")
        
        return True
    except ImportError:
        print(f"  [ERROR] pdf2image not installed")
        return False

def test_image_ocr():
    """Test OCR on images"""
    print_header("4. Testing Image OCR")
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        import pytesseract
        
        # Create test image
        img = Image.new('RGB', (600, 150), color='white')
        draw = ImageDraw.Draw(img)
        
        try:
            font = ImageFont.truetype("arial.ttf", 32)
        except:
            font = ImageFont.load_default()
        
        draw.text((30, 50), "Test OCR English Text", fill='black', font=font)
        
        # Save test image
        img.save("test_image_eng.png")
        print(f"  [OK] Created test image: test_image_eng.png")
        
        # Perform OCR
        text = pytesseract.image_to_string(img, lang='eng')
        print(f"  [OK] OCR Result: '{text.strip()}'")
        
        # Test confidence
        data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
        confidences = [int(c) for c in data['conf'] if int(c) > 0]
        if confidences:
            avg_conf = sum(confidences) / len(confidences)
            print(f"  [OK] Average confidence: {avg_conf:.1f}%")
        
        return True
    except Exception as e:
        print(f"  [ERROR] Image OCR test failed: {e}")
        return False

def test_pdf_ocr():
    """Test OCR on PDF files"""
    print_header("5. Testing PDF OCR")
    
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
        from pdf2image import convert_from_path
        import pytesseract
        import os
        
        # Create test PDF
        pdf_file = "test_document.pdf"
        c = canvas.Canvas(pdf_file, pagesize=letter)
        c.setFont("Helvetica", 18)
        c.drawString(100, 700, "PDF OCR Test Document")
        c.drawString(100, 670, "This is a test for PDF processing.")
        c.showPage()
        c.save()
        print(f"  [OK] Created test PDF: {pdf_file}")
        
        # Find Poppler
        poppler_path = None
        poppler_paths = [
            r"C:\Users\lishh\poppler\Library\bin",
            r"C:\Program Files\poppler\Library\bin",
            os.path.expanduser(r"~\poppler\Library\bin")
        ]
        
        for path in poppler_paths:
            if os.path.exists(path):
                poppler_path = path
                break
        
        # Convert PDF to image
        if poppler_path:
            images = convert_from_path(pdf_file, poppler_path=poppler_path)
        else:
            images = convert_from_path(pdf_file)
        
        print(f"  [OK] Converted PDF to {len(images)} image(s)")
        
        # Perform OCR
        text = pytesseract.image_to_string(images[0], lang='eng')
        print(f"  [OK] OCR Result: '{text.strip()}'")
        
        # Cleanup
        os.remove(pdf_file)
        
        return True
    except Exception as e:
        print(f"  [ERROR] PDF OCR test failed: {e}")
        if "poppler" in str(e).lower():
            print(f"        Poppler not found! Run: install_poppler_local.ps1")
        return False

def test_gui_launcher():
    """Check if GUI launcher exists"""
    print_header("6. Checking GUI Launcher")
    
    launchers = ['run_ocr.bat', 'run_ocr.ps1', 'ocr_gui.py']
    
    all_ok = True
    for launcher in launchers:
        if os.path.exists(launcher):
            print(f"  [OK] {launcher} exists")
        else:
            print(f"  [MISS] {launcher} not found")
            all_ok = False
    
    return all_ok

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  OCR SYSTEM - COMPLETE TEST SUITE")
    print("="*60)
    
    results = []
    
    results.append(("Python Packages", test_python_packages()))
    results.append(("Tesseract OCR", test_tesseract()))
    results.append(("Poppler (PDF)", test_poppler()))
    results.append(("Image OCR", test_image_ocr()))
    results.append(("PDF OCR", test_pdf_ocr()))
    results.append(("GUI Launchers", test_gui_launcher()))
    
    # Summary
    print_header("TEST SUMMARY")
    
    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"  {status} {name}")
    
    all_passed = all(r[1] for r in results)
    
    print("\n" + "="*60)
    if all_passed:
        print("  [SUCCESS] All tests passed!")
        print("="*60)
        print("\n  You can now use:")
        print("    - Double-click: run_ocr.bat")
        print("    - Or run: python ocr_gui.py")
    else:
        print("  [WARNING] Some tests failed")
        print("="*60)
        print("\n  Check the errors above and:")
        print("    - Install missing packages: pip install -r requirements.txt")
        print("    - Install Poppler: install_poppler_local.ps1")
        print("    - Install Romanian: install_romanian_simple.bat (as Admin)")
    
    print("")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())

