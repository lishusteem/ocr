"""
Test comparison: Before vs After image preprocessing
Shows how much preprocessing improves OCR quality
"""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import pytesseract

def create_low_quality_image():
    """Create a simulated low-quality scanned document"""
    # Create base image
    img = Image.new('RGB', (800, 400), color='#E8E8E8')  # Slightly gray background
    draw = ImageDraw.Draw(img)
    
    try:
        font_large = ImageFont.truetype("arial.ttf", 28)
        font_small = ImageFont.truetype("arial.ttf", 20)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Add text in Romanian
    text1 = "Cerere pentru eliberare act"
    text2 = "Subsemnatul Ion Popescu, domiciliat in"
    text3 = "Bucuresti, str. Mihai Eminescu nr. 15,"
    text4 = "solicit eliberarea actului de nastere."
    
    draw.text((50, 50), text1, fill='#404040', font=font_large)
    draw.text((50, 120), text2, fill='#303030', font=font_small)
    draw.text((50, 160), text3, fill='#303030', font=font_small)
    draw.text((50, 200), text4, fill='#303030', font=font_small)
    
    # Add noise to simulate poor scan quality
    pixels = img.load()
    import random
    for i in range(0, img.width, 3):
        for j in range(0, img.height, 3):
            if random.random() < 0.02:  # 2% noise
                pixels[i, j] = (random.randint(100, 200), 
                               random.randint(100, 200), 
                               random.randint(100, 200))
    
    # Reduce contrast slightly
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(0.7)
    
    return img

def preprocess_image(image):
    """Apply preprocessing (same as in GUI)"""
    from PIL import ImageEnhance, ImageFilter
    
    # Convert to grayscale
    if image.mode != 'L':
        image = image.convert('L')
    
    # Increase contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)
    
    # Increase sharpness
    enhancer = ImageEnhance.Sharpness(image)
    image = enhancer.enhance(2.0)
    
    # Denoise
    image = image.filter(ImageFilter.MedianFilter(size=3))
    
    return image

def main():
    import sys
    sys.stdout.reconfigure(encoding='utf-8') if hasattr(sys.stdout, 'reconfigure') else None
    
    print("=" * 70)
    print("  TEST CALITATE OCR - INAINTE VS DUPA PREPROCESARE")
    print("=" * 70)
    
    # Create test image
    print("\n[1/4] Creez imagine cu calitate slaba (simulare scan vechi)...")
    img_original = create_low_quality_image()
    img_original.save("test_original_low_quality.png")
    print("      Salvat: test_original_low_quality.png")
    
    # Preprocess image
    print("\n[2/4] Aplic preprocesare (contrast, sharpness, denoise)...")
    img_processed = preprocess_image(img_original.copy())
    img_processed.save("test_processed_high_quality.png")
    print("      Salvat: test_processed_high_quality.png")
    
    # Test OCR on original
    print("\n[3/4] OCR pe imaginea ORIGINALA (fara preprocesare)...")
    print("-" * 70)
    text_original = pytesseract.image_to_string(img_original, lang='ron')
    data_original = pytesseract.image_to_data(img_original, lang='ron',
                                             output_type=pytesseract.Output.DICT)
    conf_orig = [int(c) for c in data_original['conf'] if int(c) > 0]
    avg_conf_orig = sum(conf_orig) / len(conf_orig) if conf_orig else 0
    
    print(f"Text extras:\n{text_original}")
    print(f"Confidence medie: {avg_conf_orig:.1f}%")
    
    # Test OCR on processed
    print("\n[4/4] OCR pe imaginea PROCESATA (cu preprocesare)...")
    print("-" * 70)
    text_processed = pytesseract.image_to_string(img_processed, lang='ron',
                                                 config=r'--oem 3 --psm 3')
    data_processed = pytesseract.image_to_data(img_processed, lang='ron',
                                               output_type=pytesseract.Output.DICT,
                                               config=r'--oem 3 --psm 3')
    conf_proc = [int(c) for c in data_processed['conf'] if int(c) > 0]
    avg_conf_proc = sum(conf_proc) / len(conf_proc) if conf_proc else 0
    
    print(f"Text extras:\n{text_processed}")
    print(f"Confidence medie: {avg_conf_proc:.1f}%")
    
    # Summary
    print("\n" + "=" * 70)
    print("  REZULTATE COMPARATIVE")
    print("=" * 70)
    print(f"\nFara preprocesare:")
    print(f"  - Confidence: {avg_conf_orig:.1f}%")
    print(f"  - Calitate: {'Slaba' if avg_conf_orig < 70 else 'Medie' if avg_conf_orig < 85 else 'Buna'}")
    
    print(f"\nCu preprocesare:")
    print(f"  - Confidence: {avg_conf_proc:.1f}%")
    print(f"  - Calitate: {'Slaba' if avg_conf_proc < 70 else 'Medie' if avg_conf_proc < 85 else 'Buna'}")
    
    improvement = avg_conf_proc - avg_conf_orig
    print(f"\nImbunatatire: {improvement:+.1f}% {'OK' if improvement > 0 else ''}")
    
    print("\n" + "=" * 70)
    print("CONCLUZIE:")
    print("=" * 70)
    if improvement > 10:
        print("[OK] Preprocesarea imbunatateste SEMNIFICATIV calitatea OCR!")
    elif improvement > 0:
        print("[OK] Preprocesarea imbunatateste calitatea OCR")
    else:
        print("[-] Imaginea originala era deja de calitate buna")
    
    print("\nFisiere create:")
    print("  - test_original_low_quality.png (inainte)")
    print("  - test_processed_high_quality.png (dupa)")
    print("\nPoti deschide aceste imagini in GUI pentru a testa!")
    print("=" * 70)

if __name__ == "__main__":
    main()

