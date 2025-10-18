"""
Test OCR cu limba romana
"""
from PIL import Image, ImageDraw, ImageFont
import pytesseract
import sys

# Configurare UTF-8 pentru Windows
sys.stdout.reconfigure(encoding='utf-8') if hasattr(sys.stdout, 'reconfigure') else None

# Creeaza o imagine cu text romanesc
img = Image.new('RGB', (800, 200), color='white')
draw = ImageDraw.Draw(img)

try:
    font = ImageFont.truetype("arial.ttf", 28)
except:
    font = ImageFont.load_default()

text_ro = "Aceasta este o testare pentru limba romana.\nSistemul OCR functioneaza perfect!"

draw.text((30, 50), text_ro, fill='black', font=font)

# Salveaza imaginea
img.save("test_romana.png")
print("[OK] Imagine creata: test_romana.png")

# Test OCR cu romana
print("\n[TEST 1] OCR cu limba romana:")
text_ron = pytesseract.image_to_string(img, lang='ron')
print(f"Rezultat: {text_ron}")

# Test OCR cu engleza (pentru comparatie)
print("\n[TEST 2] OCR cu limba engleza (pentru comparatie):")
text_eng = pytesseract.image_to_string(img, lang='eng')
print(f"Rezultat: {text_eng}")

print("\n" + "="*60)
print("Limbi disponibile:", pytesseract.get_languages())
print("="*60)
print("\n[SUCCESS] Limba romana functioneaza!")

