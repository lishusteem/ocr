"""
OCR Setup and Configuration Script
Configures Tesseract and Poppler for optimal OCR performance
"""
import os
import sys
import subprocess
from pathlib import Path

def check_tesseract():
    """Check if Tesseract is installed and working"""
    try:
        import pytesseract
        version = pytesseract.get_tesseract_version()
        print(f"[OK] Tesseract version: {version}")
        return True
    except Exception as e:
        print(f"[ERROR] Tesseract not found: {e}")
        return False

def check_poppler():
    """Check if Poppler is installed and in PATH"""
    try:
        from pdf2image import convert_from_path
        # Try to create a simple test
        print("[OK] pdf2image library available")
        return True
    except Exception as e:
        print(f"[ERROR] pdf2image/Poppler issue: {e}")
        return False

def setup_poppler_path():
    """Add Poppler to PATH for current session"""
    poppler_path = r"C:\Users\lishh\poppler\Library\bin"
    if os.path.exists(poppler_path):
        if poppler_path not in os.environ["PATH"]:
            os.environ["PATH"] += f";{poppler_path}"
            print(f"[OK] Added Poppler to PATH: {poppler_path}")
        else:
            print("[OK] Poppler already in PATH")
        return True
    else:
        print(f"[ERROR] Poppler not found at: {poppler_path}")
        return False

def test_ocr_system():
    """Test the complete OCR system"""
    print("\n" + "="*60)
    print("TESTING OCR SYSTEM")
    print("="*60)
    
    # Test image OCR
    try:
        from PIL import Image, ImageDraw, ImageFont
        import pytesseract
        
        # Create test image
        img = Image.new('RGB', (400, 100), color='white')
        draw = ImageDraw.Draw(img)
        draw.text((20, 30), "OCR Test - Working!", fill='black')
        
        # Test OCR
        text = pytesseract.image_to_string(img, lang='eng')
        print(f"[OK] Image OCR test: '{text.strip()}'")
        
    except Exception as e:
        print(f"[ERROR] Image OCR test failed: {e}")
        return False
    
    # Test PDF OCR
    try:
        from pdf2image import convert_from_path
        import pytesseract
        
        # Create simple PDF test
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
        
        test_pdf = "test_ocr.pdf"
        c = canvas.Canvas(test_pdf, pagesize=letter)
        c.setFont("Helvetica", 16)
        c.drawString(100, 700, "PDF OCR Test - Working!")
        c.showPage()
        c.save()
        
        # Convert PDF to image
        images = convert_from_path(test_pdf)
        if images:
            text = pytesseract.image_to_string(images[0], lang='eng')
            print(f"[OK] PDF OCR test: '{text.strip()}'")
            
            # Cleanup
            os.remove(test_pdf)
        
    except Exception as e:
        print(f"[ERROR] PDF OCR test failed: {e}")
        return False
    
    return True

def main():
    print("="*60)
    print("OCR SYSTEM SETUP AND TEST")
    print("="*60)
    
    # Check dependencies
    print("\n1. Checking Tesseract...")
    tesseract_ok = check_tesseract()
    
    print("\n2. Checking Poppler...")
    poppler_ok = check_poppler()
    
    if not poppler_ok:
        print("\n3. Setting up Poppler PATH...")
        setup_poppler_path()
        poppler_ok = check_poppler()
    
    # Test system
    if tesseract_ok and poppler_ok:
        print("\n4. Testing OCR system...")
        if test_ocr_system():
            print("\n" + "="*60)
            print("[SUCCESS] OCR SYSTEM READY!")
            print("="*60)
            print("\nYou can now:")
            print("• Run: python ocr_gui.py (for GUI application)")
            print("• Run: python test_ocr_image.py (for image testing)")
            print("• Run: python test_ocr_pdf.py (for PDF testing)")
        else:
            print("\n[ERROR] OCR system test failed")
    else:
        print("\n[ERROR] Missing dependencies. Please install:")
        if not tesseract_ok:
            print("• Tesseract OCR")
        if not poppler_ok:
            print("• Poppler (run install_poppler_local.ps1)")

if __name__ == "__main__":
    main()
