# 📋 Calitate OCR - Explicații și Soluții

## 🔍 De ce rezultatele sunt slabe?

### Cauze Principale:

#### 1. **Calitatea PDF-ului scanat**
```
✗ DPI prea mic (< 200)
✗ Scanare de proastă calitate
✗ Document vechi, murdar
✗ Contrast slab
✗ Document înclinat
```

#### 2. **Limba greșită**
```
✗ Text românesc cu limbă "eng" → pierde diacritice
✗ Text mixt fără detectare corectă
```

#### 3. **Font problematic**
```
✗ Manuscris (OCR nu funcționează)
✗ Fonturi exotice/decorative
✗ Text foarte mic sau foarte mare
```

## ✅ Ce am îmbunătățit în GUI

### Îmbunătățiri Automate (versiune nouă):

#### 1. **DPI Mărit pentru PDF-uri**
```python
# ÎNAINTE:
images = convert_from_path(pdf_path)  # DPI implicit ~150-200

# ACUM:
images = convert_from_path(pdf_path, dpi=300)  # DPI 300!
```
**Rezultat:** Text mai clar, mai multe detalii

#### 2. **Preprocesare Imagine Automată**
```python
def preprocess_image(image):
    # 1. Conversie Grayscale (elimină culori inutile)
    image = image.convert('L')
    
    # 2. Contrast ++  (text mai vizibil)
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)
    
    # 3. Sharpness ++ (margini mai clare)
    enhancer = ImageEnhance.Sharpness(image)
    image = enhancer.enhance(2.0)
    
    # 4. Denoise (reduce zgomotul)
    image = image.filter(ImageFilter.MedianFilter(size=3))
    
    return image
```
**Rezultat:** Imagine optimizată automat pentru OCR

#### 3. **Setări Tesseract Optimizate**
```python
# ÎNAINTE:
text = pytesseract.image_to_string(image, lang=lang)

# ACUM:
config = r'--oem 3 --psm 3'  # Engine optimizat + segmentare
text = pytesseract.image_to_string(processed_image, lang=lang, config=config)
```
**Rezultat:** Recunoaștere mai precisă

## 📊 Când funcționează preprocesarea?

### ✅ AJUTĂ pentru:
- PDF-uri scanate la DPI mic (150-200)
- Documente cu contrast slab
- Scanări cu zgomot/pixelat
- Documente vechi, șterse

### ⚠️ NU ajută pentru:
- Manuscris (niciodată nu va funcționa bine)
- Text foarte mic (< 8pt)
- Document extrem de murdar
- Layout complex (tabele, coloane multiple)

## 🎯 Cum să obții rezultate bune

### Pasul 1: Verifică Sursa

**Întrebare:** Ce tip de document ai?

#### A. Document Digital (Word, Excel → PDF)
```
✓ Calitate excelentă așteptată: 95-99%
✓ Nu necesită preprocesare
✓ Selectează limba corectă (ron/eng)
```

#### B. Document Scanat Recent (Scanner bun)
```
✓ Calitate bună așteptată: 85-95%
✓ Asigură-te că DPI ≥ 300
✓ Preprocesare: activată automat în GUI
```

#### C. Document Scanat Vechi/Prost
```
⚠ Calitate medie așteptată: 60-85%
⚠ Rescanaează dacă e posibil
⚠ Folosește preprocesare externă (GIMP)
```

#### D. Fotografie de Document
```
✗ Calitate slabă așteptată: 30-70%
✗ Scanează în loc să fotografiezi
✗ Dacă nu poți: folosește Adobe Scan pe telefon
```

### Pasul 2: Setează Limba Corect

**FOARTE IMPORTANT!**

```
Text românesc → Selectează "ron"
Text englezesc → Selectează "eng"
Text mixt → Încearcă ambele și compară
```

**Impact limbii:**
```
Text: "Subsemnatul"
- Cu limba "ron": Subsemnatul ✓
- Cu limba "eng": Subsemnatul (poate pierde ș/ț)
```

### Pasul 3: Folosește GUI-ul Actualizat

```
1. Deschide: run_ocr.bat
2. Încarcă PDF/imagine
3. Selectează limba: ron
4. Click "Run OCR"
5. Așteaptă mesajul: "Preprocessing image..."
6. Apoi: "Running OCR..."
7. Vezi rezultatul + confidence score
```

## 📈 Interpretarea Confidence Score

```
> 90%  = Excelent - text foarte clar
80-90% = Bun - verifică câteva greșeli
70-80% = Acceptabil - verifică cu atenție
60-70% = Slab - multe greșeli posibile
< 60%  = Foarte slab - consideră rescanare
```

## 🔧 Troubleshooting Specific

### Problema: "PDF-ul se deschide dar textul e greșit"

**Verifică:**
1. ✓ Limba selectată (ron nu eng?)
2. ✓ Confidence score (sub 70%?)
3. ✓ Calitatea PDF original (DPI?)

**Soluții:**
```
→ Schimbă limba la "ron"
→ Rescanaează PDF-ul la 300 DPI
→ Deschide PDF-ul în un viewer - e clar textul?
```

### Problema: "Lipsesc caractere (ă, â, î, ș, ț)"

**Cauză:** Limba greșită!

**Soluție:**
```
✓ Selectează limba "ron" în loc de "eng"
✓ Restartează OCR-ul
✓ Verifică că ron.traineddata e instalat
```

**Verificare:**
```bash
python -c "import pytesseract; print(pytesseract.get_languages())"
# Ar trebui să vezi: ['eng', 'osd', 'ron']
```

### Problema: "Cuvinte lipite sau spații greșite"

**Cauză:** Layout complex sau calitate slabă

**Soluții:**
```
→ Încearcă PSM diferit (vezi mai jos)
→ Preprocesează extern (GIMP)
→ Verifică că documentul e drept (nu înclinat)
```

### Problema: "Cifre confundate cu litere (0 vs O, 1 vs l)"

**Cauză:** Font sau calitate

**Soluții:**
```
→ Mărește DPI la 400 (editează ocr_gui.py linia 176)
→ Verifică manual cifrele importante
→ Folosește font monospaced la rescanare (Courier)
```

## ⚙️ Setări Avansate PSM

Dacă rezultatele sunt proaste, poți încerca PSM diferit.

**Editează `ocr_gui.py`, linia 266:**

```python
# Pentru document normal (implicit):
custom_config = r'--oem 3 --psm 3'

# Pentru pagină simplă de text:
custom_config = r'--oem 3 --psm 6'

# Pentru text într-o singură linie:
custom_config = r'--oem 3 --psm 7'

# Pentru text împrăștiat:
custom_config = r'--oem 3 --psm 11'
```

### Tabel PSM (Page Segmentation Mode):

| PSM | Descriere | Folosește pentru |
|-----|-----------|-----------------|
| **3** | **Auto (implicit)** | **Majoritatea documentelor** |
| 6 | Bloc uniform de text | Pagini simple, fără layout complex |
| 7 | O singură linie | Titluri, etichete, formulare |
| 11 | Text împrăștiat | Layout nestructurat, text răzle |

## 🎓 Best Practices

### Pentru Scanare:

```
✓ DPI: 300 (minimum)
✓ Mod: Text sau Black&White (nu Photo/Color)
✓ Format: PDF sau PNG
✓ Contrast: Automat sau Manual (text negru, fundal alb)
✓ Orientare: Dreaptă (folosește preview)
```

### Pentru OCR:

```
✓ Selectează limba corectă ÎNTOTDEAUNA
✓ Verifică confidence score
✓ Pentru documente importante: verifică manual
✓ Salvează rezultatul pentru backup
```

### Pentru Calitate Maximă:

```
1. Scanează la 300+ DPI
2. Document curat, drept
3. Folosește "ron" pentru text românesc
4. Verifică preview-ul înainte de OCR
5. Dacă confidence < 80%, rescanaează
```

## 📝 Exemple Comparative

### Exemplu 1: Document Oficial

```
Tip: Cerere eliberare act
Scanare: 300 DPI, scanner HP
Limba: ron

Rezultat:
- Confidence: 92%
- Calitate: Excelentă
- Erori: 1-2 cuvinte din 200
```

### Exemplu 2: Document Vechi

```
Tip: Acte din anii '90
Scanare: 200 DPI, xerox vechi
Limba: ron

Rezultat:
- Confidence: 68%
- Calitate: Medie-slabă
- Erori: 10-15 cuvinte din 200
- Soluție: Rescanare la 300 DPI → 85%
```

### Exemplu 3: Fotografie Document

```
Tip: Poză cu telefonul
Calitate: Variabilă, lighting rău
Limba: ron

Rezultat:
- Confidence: 45%
- Calitate: Slabă
- Soluție: Folosește scanner sau Adobe Scan app
```

## 🚀 Workflow Recomandat

```
┌─────────────────────────────────────┐
│  1. Ai document fizic?              │
│     Scanează la 300 DPI             │
│     (nu fotografia!)                │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  2. Deschide în run_ocr.bat         │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  3. Selectează limba:                │
│     - "ron" pentru română            │
│     - "eng" pentru engleză           │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  4. Click "Run OCR"                  │
│     Așteaptă preprocesarea...        │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  5. Verifică confidence score        │
│     > 85% → Excelent!                │
│     < 70% → Verifică manual          │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  6. Salvează rezultatul              │
│     Click "Save Text"                │
└─────────────────────────────────────┘
```

## 💡 Tips Finale

### ✓ DO:
- Folosește limba română ("ron") pentru text românesc
- Verifică confidence score după OCR
- Rescanaează dacă confidence < 70%
- Testează pe documente simple mai întâi

### ✗ DON'T:
- Nu fotografia documente în loc să le scanezi
- Nu folosi limba engleză pentru text românesc
- Nu aștepta miracole de la documente foarte proaste
- Nu uita să salvezi rezultatul!

---

## 🎯 Rezumat Rapid

**Pentru rezultate bune:**
1. ✅ Scanează la 300 DPI
2. ✅ Selectează limba "ron"
3. ✅ Folosește GUI-ul actualizat (cu preprocesare automată)
4. ✅ Verifică confidence score
5. ✅ Corectează manual dacă e necesar

**Sistem actualizat cu:**
- DPI 300 pentru PDF-uri
- Preprocesare automată (contrast, sharpness, denoise)
- Setări Tesseract optimizate
- Limba română instalată

**Acum doar încarcă și rulează OCR!** 🚀

