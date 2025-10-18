# 🚀 Quick Start - OCR System

## Prima Rulare (Setup)

```bash
# 1. Instalează pachetele Python
pip install -r requirements.txt

# 2. Instalează Poppler (pentru PDF-uri)
powershell -ExecutionPolicy Bypass -File install_poppler_local.ps1

# 3. (Opțional) Instalează limba română
# Click dreapta pe install_romanian_simple.bat → Run as administrator
```

## Pornire Aplicație

### Metoda 1 (Recomandată):
```
Dublu-click pe: run_ocr.bat
```

### Metoda 2 (Din terminal):
```bash
cd "D:\implicare civica\ocr"
python ocr_gui.py
```

### Metoda 3 (PowerShell):
```powershell
.\run_ocr.ps1
```

## Utilizare

1. **📁 Open Image** - Deschide imagini (PNG, JPG, TIFF, etc.)
2. **📄 Open PDF** - Deschide PDF-uri (conversie automată)
3. **🔍 Run OCR** - Extrage textul
4. **💾 Save Text** - Salvează rezultatul
5. **Language** - Selectează limba (eng/ron/osd)

## Teste Rapide

```bash
# Test imagini
python test_ocr_image.py

# Test PDF-uri
python test_ocr_pdf.py

# Test complet sistem
python setup_ocr.py
```

## Verificare Limbi Disponibile

```bash
python -c "import pytesseract; print(pytesseract.get_languages())"
```

## Probleme Frecvente

### PDF-urile nu se deschid?
✅ Folosește `run_ocr.bat` în loc de `python ocr_gui.py` direct

### Limba română nu apare?
✅ Rulează `install_romanian_simple.bat` ca Administrator

### Eroare "Tesseract not found"?
✅ Verifică PATH sau configurează manual în `ocr_gui.py` linia 13

## Fișiere Importante

- `run_ocr.bat` - Launcher principal (recomandatpointer dublu-click)
- `ocr_gui.py` - Aplicația principală
- `install_romanian_simple.bat` - Instalare limbă română (ca Admin)
- `install_poppler_local.ps1` - Instalare Poppler pentru PDF-uri
- `ron.traineddata` - Fișier limbă română (gata descărcat)

## Structură Directoare

```
D:\implicare civica\ocr\
├── run_ocr.bat              ← START AICI (dublu-click)
├── ocr_gui.py               ← Aplicația principală
├── ron.traineddata          ← Limba română (pentru instalare)
├── install_romanian_simple.bat  ← Instalare română (ca Admin)
├── install_poppler_local.ps1    ← Instalare Poppler
├── requirements.txt         ← Dependențe Python
└── README.md                ← Documentație completă
```

## One-Liner pentru Verificare Completă

```bash
python -c "import pytesseract, pdf2image; from PIL import Image; print('✓ All OK'); print('Languages:', pytesseract.get_languages())"
```

---

**Probleme?** Vezi `README.md` pentru troubleshooting detaliat.

