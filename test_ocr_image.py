"""
Test script for Tesseract OCR with image files
"""
import os
from PIL import Image
import pytesseract

# Uncomment and modify if tesseract is not in PATH
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


def test_tesseract_installation():
    """Check if Tesseract is properly installed"""
    try:
        version = pytesseract.get_tesseract_version()
        print(f"[OK] Tesseract version: {version}")
        return True
    except Exception as e:
        print(f"[ERROR] Tesseract not found: {e}")
        print("Please install Tesseract and add it to PATH")
        return False


def test_ocr_on_image(image_path):
    """Perform OCR on an image file"""
    try:
        # Open image
        img = Image.open(image_path)
        print(f"\n[INFO] Processing: {image_path}")
        print(f"   Image size: {img.size}")
        print(f"   Image mode: {img.mode}")
        
        # Perform OCR
        text = pytesseract.image_to_string(img, lang='eng')
        
        # Get detailed information
        data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
        
        print(f"\n[RESULT] Extracted text:")
        print("-" * 50)
        print(text)
        print("-" * 50)
        
        # Confidence scores
        confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
        if confidences:
            avg_confidence = sum(confidences) / len(confidences)
            print(f"\n[STATS] Average confidence: {avg_confidence:.2f}%")
        
        return text
    
    except FileNotFoundError:
        print(f"[ERROR] File not found: {image_path}")
        return None
    except Exception as e:
        print(f"[ERROR] Error processing image: {e}")
        return None


def create_sample_image():
    """Create a simple test image with text"""
    from PIL import ImageDraw, ImageFont
    
    # Create a white image
    img = Image.new('RGB', (800, 200), color='white')
    draw = ImageDraw.Draw(img)
    
    # Add text
    text = "Hello! This is a test for Tesseract OCR.\nIt can read text from images."
    
    try:
        # Try to use a nice font
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        # Fall back to default font
        font = ImageFont.load_default()
    
    draw.text((50, 50), text, fill='black', font=font)
    
    # Save image
    sample_path = "sample_text.png"
    img.save(sample_path)
    print(f"[OK] Created sample image: {sample_path}")
    
    return sample_path


def main():
    print("=" * 60)
    print("TESSERACT OCR - IMAGE TEST")
    print("=" * 60)
    
    # Test installation
    if not test_tesseract_installation():
        return
    
    # List available languages
    try:
        languages = pytesseract.get_languages()
        print(f"\n[INFO] Available languages: {', '.join(languages)}")
    except:
        pass
    
    # Create and test with sample image
    print("\n" + "=" * 60)
    print("Testing with sample image")
    print("=" * 60)
    
    sample_image = create_sample_image()
    test_ocr_on_image(sample_image)
    
    print("\n" + "=" * 60)
    print("Test complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()

