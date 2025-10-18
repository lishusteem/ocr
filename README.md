# 🔍 Advanced OCR System - Romanian Text Recognition

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Tesseract](https://img.shields.io/badge/Tesseract-5.0%2B-green.svg)](https://github.com/tesseract-ocr/tesseract)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Sistem avansat de recunoaștere optică a caracterelor (OCR) optimizat pentru limba română, cu suport pentru procesare PDF multi-pagină și optimizări de performanță.**

[English](#english-version) | [Română](#versiunea-română)

---

## 📋 Versiunea Română

### ✨ Caracteristici Principale

- 🎯 **8 Strategii OCR Avansate**: Preprocessing automat cu selectare inteligentă a celei mai bune strategii
- 🇷🇴 **Optimizat pentru Limba Română**: Suport dedicat pentru caractere speciale românești
- 📄 **Procesare PDF Multi-Pagină**: Procesează documente întregi cu progress în timp real
- ⚡ **Optimizări Performanță**:
  - **Lazy Loading**: Încarcă pagini PDF doar când sunt necesare
  - **Adaptive DPI**: Ajustează automat calitatea conversiei bazat pe conținut
  - **Streaming Processing**: Procesare paralelă cu overhead minim de RAM
- 🖼️ **Suport Multiple Formate**: JPG, PNG, TIFF, BMP, PDF
- 💻 **Interfață Grafică Intuitivă**: GUI modern cu tkinter
- 📊 **Rapoarte Detaliate**: Confidence scores și comparații între strategii

### 🚀 Instalare Rapidă

#### Prerequisite
- Python 3.8 sau mai nou
- Windows 10/11 (adaptat pentru Windows, dar funcționează pe Linux/Mac)

#### Pași de Instalare

1. **Clonează repository-ul**
```bash
git clone https://github.com/yourusername/ocr-romanian-advanced.git
cd ocr-romanian-advanced
```

2. **Instalează dependențele Python**
```bash
pip install -r requirements_advanced.txt
```

3. **Instalează Tesseract OCR**
   - Descarcă de la: https://github.com/UB-Mannheim/tesseract/wiki
   - Instalează și adaugă la PATH

4. **Instalează Poppler** (pentru PDF)
```powershell
# Rulează în PowerShell
.\install_poppler_local.ps1
```

5. **Instalează limba română**
```powershell
# Rulează ca Administrator
.\install_romanian.ps1
```

### 📖 Utilizare

#### Versiunea Optimizată (V3 - Recomandat)
```bash
# Windows
run_ocr_v3_optimized.bat

# Linux/Mac
python ocr_gui_v3_optimized.py
```

#### Versiunea Avansată (V2)
```bash
# Windows
run_ocr_v2.bat

# Linux/Mac
python ocr_gui_v2.py
```

### 📚 Ghiduri și Documentație

- 📘 **[V3_OPTIMIZED_GUIDE.md](V3_OPTIMIZED_GUIDE.md)** - Ghid complet pentru versiunea optimizată
- 📙 **[MULTI_PAGE_GUIDE.md](MULTI_PAGE_GUIDE.md)** - Procesare documente multi-pagină
- 📗 **[GHID_CALITATE_OCR.md](GHID_CALITATE_OCR.md)** - Îmbunătățirea calității OCR
- 📕 **[CALITATE_OCR_EXPLICAT.md](CALITATE_OCR_EXPLICAT.md)** - Explicații tehnice detaliate

### 🎨 Strategii OCR Disponibile

1. **High Contrast** - Contrast și sharpness ridicat
2. **Binary** - Conversie la alb-negru cu threshold
3. **Adaptive** - Threshold adaptiv cu OpenCV
4. **Upscaled** - Mărire imagine pentru text mic
5. **Morphological** - Operații morfologice pentru curățare
6. **Edge Enhanced** - Accentuare contururi
7. **Bilateral** - Filter bilateral pentru denoising
8. **CLAHE** - Adaptive histogram equalization

### 🔧 Teste și Verificare

```bash
# Test complet sistem
python test_full_system.py

# Test specific limba română
python test_romanian.py

# Comparație calitate OCR
python test_quality_comparison.py
```

### 📊 Performanță

| Versiune | RAM Usage | CPU Usage | Timp/Pagină |
|----------|-----------|-----------|-------------|
| V1 Basic | 100% pages | High | ~3-5s |
| V2 Advanced | 100% pages | Very High | ~15-20s |
| **V3 Optimized** | **~2 pages** | **Balanced** | **~5-8s** |

### 🤝 Contribuții

Contribuțiile sunt binevenite! Vezi [CONTRIBUTING.md](CONTRIBUTING.md) pentru detalii.

1. Fork repository-ul
2. Creează un branch pentru feature-ul tău (`git checkout -b feature/AmazingFeature`)
3. Commit schimbările (`git commit -m 'Add some AmazingFeature'`)
4. Push la branch (`git push origin feature/AmazingFeature`)
5. Deschide un Pull Request

### 📝 Licență

Acest proiect este licențiat sub MIT License - vezi [LICENSE](LICENSE) pentru detalii.

### 🙏 Mulțumiri

- Tesseract OCR Team
- pdf2image și Poppler
- OpenCV Community
- Comunitatea Python România

---

## 📋 English Version

### ✨ Key Features

- 🎯 **8 Advanced OCR Strategies**: Automatic preprocessing with intelligent best-result selection
- 🇷🇴 **Romanian Language Optimized**: Dedicated support for Romanian special characters
- 📄 **Multi-Page PDF Processing**: Process entire documents with real-time progress
- ⚡ **Performance Optimizations**:
  - **Lazy Loading**: Load PDF pages only when needed
  - **Adaptive DPI**: Automatically adjust conversion quality based on content
  - **Streaming Processing**: Parallel processing with minimal RAM overhead
- 🖼️ **Multiple Format Support**: JPG, PNG, TIFF, BMP, PDF
- 💻 **Intuitive GUI**: Modern interface with tkinter
- 📊 **Detailed Reports**: Confidence scores and strategy comparisons

### 🚀 Quick Start

#### Prerequisites
- Python 3.8 or newer
- Windows 10/11 (adapted for Windows, works on Linux/Mac)

#### Installation Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ocr-romanian-advanced.git
cd ocr-romanian-advanced
```

2. **Install Python dependencies**
```bash
pip install -r requirements_advanced.txt
```

3. **Install Tesseract OCR**
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Install and add to PATH

4. **Install Poppler** (for PDF support)
```powershell
# Run in PowerShell
.\install_poppler_local.ps1
```

5. **Install Romanian language**
```powershell
# Run as Administrator
.\install_romanian.ps1
```

### 📖 Usage

#### Optimized Version (V3 - Recommended)
```bash
# Windows
run_ocr_v3_optimized.bat

# Linux/Mac
python ocr_gui_v3_optimized.py
```

#### Advanced Version (V2)
```bash
# Windows
run_ocr_v2.bat

# Linux/Mac
python ocr_gui_v2.py
```

### 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

---

## 📞 Contact & Support

- 🐛 [Report Issues](https://github.com/yourusername/ocr-romanian-advanced/issues)
- 💡 [Feature Requests](https://github.com/yourusername/ocr-romanian-advanced/issues/new)
- 📧 Email: your.email@example.com

---

**Made with ❤️ for the Romanian community**
