"""
Test script for Tesseract OCR with PDF files
Requires: pytesseract, pdf2image, Pillow, and Poppler installed
"""
import os
from pdf2image import convert_from_path
from PIL import Image
import pytesseract

# Uncomment and modify if tesseract is not in PATH
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Uncomment and modify if poppler is not in PATH
# POPPLER_PATH = r'C:\Program Files\poppler\Library\bin'


def test_dependencies():
    """Check if all dependencies are properly installed"""
    print("Checking dependencies...\n")
    
    # Test Tesseract
    try:
        version = pytesseract.get_tesseract_version()
        print(f"[OK] Tesseract version: {version}")
    except Exception as e:
        print(f"[ERROR] Tesseract not found: {e}")
        return False
    
    # Test Poppler (via pdf2image)
    try:
        # This will fail if poppler is not installed
        from pdf2image.exceptions import PDFInfoNotInstalledError
        print("[OK] pdf2image library installed")
    except ImportError:
        print("[ERROR] pdf2image not installed. Run: pip install pdf2image")
        return False
    
    print("[OK] All dependencies check passed\n")
    return True


def pdf_to_text(pdf_path, poppler_path=None):
    """
    Extract text from PDF using OCR
    
    Args:
        pdf_path: Path to the PDF file
        poppler_path: Path to poppler bin directory (if not in PATH)
    
    Returns:
        Extracted text from all pages
    """
    try:
        print(f"[INFO] Processing PDF: {pdf_path}\n")
        
        # Convert PDF to images
        print("Converting PDF to images...")
        if poppler_path:
            images = convert_from_path(pdf_path, poppler_path=poppler_path)
        else:
            images = convert_from_path(pdf_path)
        
        print(f"[OK] Converted {len(images)} page(s) to images\n")
        
        # Extract text from each page
        full_text = []
        
        for i, image in enumerate(images, 1):
            print(f"Processing page {i}/{len(images)}...")
            
            # Perform OCR
            text = pytesseract.image_to_string(image, lang='eng')
            
            # Get confidence
            data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
            confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
            if confidences:
                avg_confidence = sum(confidences) / len(confidences)
                print(f"  Average confidence: {avg_confidence:.2f}%")
            
            full_text.append(f"--- Page {i} ---\n{text}")
        
        return "\n\n".join(full_text)
    
    except FileNotFoundError:
        print(f"[ERROR] File not found: {pdf_path}")
        return None
    except Exception as e:
        print(f"[ERROR] Error processing PDF: {e}")
        if "poppler" in str(e).lower():
            print("\n[HINT] Make sure Poppler is installed and in PATH")
            print("   Download from: https://github.com/oschwartz10612/poppler-windows/releases")
        return None


def create_sample_pdf():
    """Create a simple test PDF with text"""
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
        
        pdf_path = "sample_document.pdf"
        c = canvas.Canvas(pdf_path, pagesize=letter)
        
        # Add text to PDF
        c.setFont("Helvetica", 24)
        c.drawString(100, 700, "Tesseract OCR Test Document")
        
        c.setFont("Helvetica", 14)
        c.drawString(100, 650, "This is a sample PDF for testing OCR capabilities.")
        c.drawString(100, 630, "Tesseract can extract this text from the PDF.")
        c.drawString(100, 610, "")
        c.drawString(100, 590, "Key Features:")
        c.drawString(120, 570, "• Open-source OCR engine")
        c.drawString(120, 550, "• Supports 100+ languages")
        c.drawString(120, 530, "• Developed by Google")
        c.drawString(120, 510, "• Command-line and API access")
        
        c.showPage()
        c.save()
        
        print(f"[OK] Created sample PDF: {pdf_path}\n")
        return pdf_path
    
    except ImportError:
        print("[WARNING] reportlab not installed. Skipping PDF creation.")
        print("  Install with: pip install reportlab\n")
        return None


def main():
    print("=" * 70)
    print("TESSERACT OCR - PDF TEST")
    print("=" * 70)
    print()
    
    # Test dependencies
    if not test_dependencies():
        print("\n⚠ Please install missing dependencies and try again.")
        return
    
    # Uncomment if poppler is not in PATH
    # poppler_path = r'C:\Program Files\poppler\Library\bin'
    poppler_path = None
    
    # Create sample PDF
    print("=" * 70)
    print("Creating sample PDF")
    print("=" * 70)
    print()
    
    sample_pdf = create_sample_pdf()
    
    if sample_pdf and os.path.exists(sample_pdf):
        # Test OCR on sample PDF
        print("=" * 70)
        print("Extracting text from PDF")
        print("=" * 70)
        print()
        
        text = pdf_to_text(sample_pdf, poppler_path)
        
        if text:
            print("\n" + "=" * 70)
            print("EXTRACTED TEXT")
            print("=" * 70)
            print(text)
            print("=" * 70)
            
            # Save to file
            output_path = "extracted_text.txt"
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"\n[OK] Text saved to: {output_path}")
    
    print("\n" + "=" * 70)
    print("Test complete!")
    print("=" * 70)
    print("\n[HINT] To test with your own PDF:")
    print("   text = pdf_to_text('your_file.pdf')")


if __name__ == "__main__":
    main()

