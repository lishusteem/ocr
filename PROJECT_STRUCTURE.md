# 📁 Structura Proiect - OCR Romanian Advanced

## 🎯 Fișiere Principale

### Aplicații OCR
| Fișier | Descriere | Versiune | Status |
|--------|-----------|----------|--------|
| `ocr_gui.py` | GUI Basic - OCR simplu | V1 | ✅ Stabil |
| `ocr_gui_v2.py` | GUI Avansat - 8 strategii OCR | V2 | ✅ Stabil |
| `ocr_gui_v3_optimized.py` | GUI Optimizat - Lazy/Adaptive/Streaming | V3 | ⭐ **RECOMANDAT** |
| `ocr_advanced.py` | Engine OCR cu strategii multiple | Core | ✅ Stabil |

### Launchers (Windows)
| Fișier | Descriere |
|--------|-----------|
| `run_ocr.bat` | Launcher pentru V1 |
| `run_ocr_v2.bat` | Launcher pentru V2 |
| `run_ocr_v3_optimized.bat` | ⭐ **Launcher pentru V3** |

### Scripts Instalare
| Fișier | Descriere | Requires Admin |
|--------|-----------|----------------|
| `install_poppler_local.ps1` | Instalare Poppler (PDF support) | ❌ Nu |
| `install_romanian.ps1` | Instalare limba română | ✅ **Da** |
| `install_romanian_simple.bat` | Instalare română (alternativ) | ✅ **Da** |

### Dependencies
| Fișier | Descriere |
|--------|-----------|
| `requirements.txt` | Dependențe Python pentru V1 |
| `requirements_advanced.txt` | ⭐ **Dependențe pentru V2/V3** (include OpenCV) |

---

## 📚 Documentație

### Ghiduri Utilizare
| Fișier | Descriere | Prioritate |
|--------|-----------|------------|
| `README.md` | ⭐ **README principal** - Start aici | 🔴 HIGH |
| `GITHUB_SETUP.md` | Ghid complet upload pe GitHub | 🔴 HIGH |
| `V3_OPTIMIZED_GUIDE.md` | Documentație V3 - Optimizări | 🟡 MEDIUM |
| `MULTI_PAGE_GUIDE.md` | Procesare PDF multi-pagină | 🟡 MEDIUM |
| `GHID_CALITATE_OCR.md` | Îmbunătățire calitate OCR | 🟢 LOW |
| `CALITATE_OCR_EXPLICAT.md` | Explicații tehnice OCR | 🟢 LOW |

### Documentație Dezvoltare
| Fișier | Descriere |
|--------|-----------|
| `CONTRIBUTING.md` | Ghid pentru contribuții |
| `LICENSE` | Licență MIT |
| `PROJECT_STRUCTURE.md` | Acest fișier - Structura proiect |

### Documente Legacy/Arhivă
| Fișier | Status | Notă |
|--------|--------|------|
| `📚_COMPLETE_SYSTEM.txt` | 📦 Arhivă | Documentație V2 |
| `🚀_START_HERE.txt` | 📦 Arhivă | Start guide vechi |
| `🚀_V3_OPTIMIZED.txt` | 📦 Arhivă | Summary V3 |
| `README_V2.md` | 📦 Arhivă | README pentru V2 |
| `QUICK_START.md` | 📦 Arhivă | Quick start V1 |
| `START_HERE_V2.md` | 📦 Arhivă | Start guide V2 |
| `TESSERACT_SETUP.md` | 📦 Arhivă | Setup Tesseract vechi |
| `STRATEGII_EXPLICATE.md` | 📦 Arhivă | Explicații strategii |
| `FINAL_V3_UPGRADE.md` | 📦 Arhivă | Documentație upgrade V3 |
| `INSTRUCTIUNI_FINALE.md` | 📦 Arhivă | Instrucțiuni vechi |
| `REZUMAT_FINAL.txt` | 📦 Arhivă | Summary vechi |
| `INDEX.md` | 📦 Arhivă | Index vechi |

---

## 🧪 Fișiere Test

### Scripts Test
| Fișier | Descriere | Folosire |
|--------|-----------|----------|
| `test_full_system.py` | ⭐ **Test complet sistem** | Primul test de rulat |
| `test_romanian.py` | Test limba română | Test specific română |
| `test_ocr_image.py` | Test OCR pe imagini | Test basic imagini |
| `test_ocr_pdf.py` | Test OCR pe PDF | Test basic PDF |
| `test_quality_comparison.py` | Comparație calitate preprocessing | Test calitate |

### Fișiere Test Sample
| Fișier | Tip | Descriere |
|--------|-----|-----------|
| `sample_text.png` | Imagine | Exemplu test imagine |
| `sample_document.pdf` | PDF | Exemplu test PDF |
| `test_image_eng.png` | Imagine | Test engleză |
| `test_romana.png` | Imagine | Test română |
| `test_original_low_quality.png` | Imagine | Exemplu calitate joasă |
| `test_processed_high_quality.png` | Imagine | Exemplu după procesare |
| `ron.traineddata` | Tesseract Data | ⚠️ Language data (trebuie mutat în Tesseract) |

---

## 📂 Directoare

### `ocr2/`
Conține fișiere diverse și addon Tesseract pentru NVDA:
- `legea_544_cereri_chatbot.json` - Date aplicație specifică
- `legea_544_cereri_compact.json` - Date aplicație specifică
- `institutii_publice_romania.ndjson` - Date aplicație specifică
- `tesseractOCR-master/` - ⚠️ **MARE** - Addon NVDA cu Tesseract embedded

**Notă**: Directorul `ocr2/` nu este esențial pentru sistemul OCR principal și poate fi exclus din Git.

### `.github/workflows/`
Conține configurații GitHub Actions pentru CI/CD:
- `tests.yml` - Automated testing pe push/PR

### `__pycache__/`
Cache Python - **IGNORAT** de Git (.gitignore)

---

## 🎯 Fișiere pentru GitHub

### Esențiale (INCLUDE)
✅ Toate fișierele `.py` (aplicații și teste)
✅ Toate fișierele `.bat` și `.ps1` (launchers și installers)
✅ Toate fișierele `.md` principale (README, CONTRIBUTING, etc.)
✅ Fișierele de configurare: `.gitignore`, `LICENSE`
✅ `requirements.txt` și `requirements_advanced.txt`
✅ Fișierele sample: `sample_*.png`, `sample_*.pdf`
✅ `.github/workflows/` - CI/CD

### Opționale (Decide tu)
⚠️ `ocr2/` - Conține addon NVDA (mare, ~50+ MB cu binaries)
  - **Recomandare**: Exclude dacă nu e necesar pentru proiect
  - Dacă incluzi, adaugă `ocr2/tesseractOCR-master/addon/libs/` la `.gitignore`

### Exclude (Nu include)
❌ `__pycache__/` - Cache Python
❌ `*.pyc`, `*.pyo` - Bytecode Python
❌ Fișiere `.log`, `.tmp` - Temporare
❌ Output-uri OCR generate (dacă există)
❌ Binaries mari (.dll, .exe) din `ocr2/`

---

## 📊 Dimensiuni Estimate

| Categorie | Dimensiune |
|-----------|------------|
| Core Python files | ~100 KB |
| Documentation | ~200 KB |
| Test files (images) | ~1-2 MB |
| Scripts & configs | ~50 KB |
| **Total (fără ocr2/)** | **~2-3 MB** |
| ocr2/ cu binaries | +50-100 MB |

---

## 🚀 Quick Reference

### Pentru Utilizatori Noi
1. Citește: `README.md`
2. Instalează dependențe: `requirements_advanced.txt`
3. Rulează: `run_ocr_v3_optimized.bat`
4. Vezi: `V3_OPTIMIZED_GUIDE.md` pentru detalii

### Pentru Dezvoltatori
1. Citește: `CONTRIBUTING.md`
2. Setup: `requirements_advanced.txt` + dev tools
3. Testează: `test_full_system.py`
4. Dezvoltă: Vezi structura în `ocr_advanced.py`

### Pentru Upload GitHub
1. Citește: `GITHUB_SETUP.md`
2. Verifică: `.gitignore` funcționează
3. Decide: Include/Exclude `ocr2/`
4. Upload: Urmează pașii din `GITHUB_SETUP.md`

---

## 🔄 Workflow Recomandat GitHub

```bash
# 1. Verifică ce va fi inclus
git status

# 2. Exclude ocr2/ dacă e prea mare (opțional)
echo "ocr2/" >> .gitignore

# 3. Adaugă fișiere
git add .

# 4. Verifică din nou
git status

# 5. Commit
git commit -m "Initial commit: OCR Romanian Advanced V3"

# 6. Push
git push -u origin main
```

---

## 📞 Întrebări Frecvente

**Q: Care versiune să folosesc?**
A: **V3 Optimized** (`ocr_gui_v3_optimized.py`) - cel mai bun compromis între calitate și performanță

**Q: Trebuie să includ ocr2/ pe GitHub?**
A: Nu, dacă nu folosești addon-ul NVDA. E separat de sistemul OCR principal.

**Q: Care fișiere de documentație sunt importante?**
A: `README.md`, `CONTRIBUTING.md`, `V3_OPTIMIZED_GUIDE.md`, `GITHUB_SETUP.md`

**Q: Cum știu ce fișiere sunt ignorate?**
A: Rulează `git status` - doar fișierele listate vor fi incluse

**Q: Ce fac cu fișierele arhivă (📚, 🚀)?**
A: Poți să le ștergi sau le poți muta într-un folder `docs/archive/`

---

**Actualizat**: 2025-10-18
**Versiune Document**: 1.0

