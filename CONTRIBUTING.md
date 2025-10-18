# Contributing to Advanced OCR System

Mulțumim pentru interesul de a contribui! 🎉

## 🌍 Limba / Language

Acest document este disponibil în:
- [Română](#ghid-contribuție-română)
- [English](#contribution-guide-english)

---

## 🇷🇴 Ghid Contribuție - Română

### 📋 Cum pot contribui?

Există mai multe moduri în care poți contribui la acest proiect:

1. **Raportare Bug-uri** 🐛
2. **Sugestii de Features** 💡
3. **Îmbunătățiri Cod** 🔧
4. **Documentație** 📚
5. **Traduceri** 🌐
6. **Teste și Exemple** ✅

### 🐛 Raportare Bug-uri

Când raportezi un bug, te rugăm să incluzi:

- **Titlu descriptiv** și clar
- **Pași pentru reproducere** - exact ce ai făcut
- **Comportament așteptat** - ce ar fi trebuit să se întâmple
- **Comportament actual** - ce s-a întâmplat de fapt
- **Screenshots** - dacă sunt relevante
- **Informații sistem**:
  - Versiune Python
  - Versiune Tesseract
  - Sistem de operare
  - Versiune aplicație (V1/V2/V3)

#### Template Bug Report

```markdown
## Descriere Bug
[Descriere clară și concisă a problemei]

## Pași pentru Reproducere
1. Deschide aplicația...
2. Selectează fișier...
3. Apasă buton...
4. Vezi eroarea...

## Comportament Așteptat
[Ce ar fi trebuit să se întâmple]

## Comportament Actual
[Ce s-a întâmplat de fapt]

## Screenshots
[Dacă este cazul]

## Mediu
- OS: Windows 11
- Python: 3.11.0
- Tesseract: 5.3.0
- Versiune: V3 Optimized

## Informații Adiționale
[Orice altceva relevant]
```

### 💡 Sugestii de Features

Pentru sugestii de features noi:

1. **Verifică** dacă feature-ul nu este deja în development
2. **Descrie clar** ce vrei să adaugi
3. **Explică de ce** este util
4. **Dă exemple** de utilizare
5. **Consideră impactul** asupra performanței

### 🔧 Contribuții Cod

#### Setup Environment

```bash
# Clone repository
git clone https://github.com/yourusername/ocr-romanian-advanced.git
cd ocr-romanian-advanced

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements_advanced.txt

# Install development dependencies
pip install pytest black flake8 mypy
```

#### Coding Standards

- **Python Style**: Urmărește [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- **Formatare**: Folosește `black` pentru formatare automată
- **Linting**: Rulează `flake8` înainte de commit
- **Type Hints**: Folosește type hints unde este posibil
- **Docstrings**: Documentează funcțiile și clasele

```bash
# Format code
black .

# Check linting
flake8 .

# Run tests
pytest
```

#### Git Workflow

1. **Fork** repository-ul
2. **Clone** fork-ul tău
3. **Creează branch** pentru feature-ul tău:
   ```bash
   git checkout -b feature/nume-feature
   # sau
   git checkout -b fix/nume-bug
   ```
4. **Commit** schimbările:
   ```bash
   git commit -m "Add: descriere clară a ce ai adăugat"
   git commit -m "Fix: descriere bug rezolvat"
   git commit -m "Update: descriere ce ai modificat"
   ```
5. **Push** la fork:
   ```bash
   git push origin feature/nume-feature
   ```
6. **Deschide Pull Request** pe repository-ul principal

#### Commit Message Guidelines

Folosește prefixe clare:

- `Add:` - adaugă feature nou
- `Fix:` - rezolvă bug
- `Update:` - modifică feature existent
- `Remove:` - șterge cod/feature
- `Refactor:` - refactorizare fără schimbare funcționalitate
- `Docs:` - modificări documentație
- `Test:` - adaugă sau modifică teste
- `Style:` - formatare, spații, etc

Exemple:
```
Add: Romanian language auto-detection
Fix: PDF processing memory leak on large files
Update: Adaptive DPI threshold from 90 to 85
Docs: Add examples for multi-page processing
```

### 📚 Contribuții Documentație

Documentația este la fel de importantă ca și codul!

- Corecții typo-uri
- Clarificări
- Exemple noi
- Tutoriale
- Traduceri în alte limbi

### ✅ Teste

Când adaugi cod nou:

1. **Adaugă teste** pentru funcționalitatea nouă
2. **Asigură-te** că toate testele existente trec
3. **Testează manual** pe diferite tipuri de fișiere

```bash
# Run all tests
pytest

# Run specific test
pytest test_ocr_image.py

# Run with coverage
pytest --cov=.
```

### 📝 Pull Request Process

1. **Actualizează** documentația dacă este necesar
2. **Adaugă teste** pentru cod nou
3. **Asigură-te** că toate testele trec
4. **Descrie clar** ce face PR-ul în descriere
5. **Link-uri** la issues relevante
6. **Screenshots** pentru schimbări UI

#### Template Pull Request

```markdown
## Descriere
[Descriere clară a ce face acest PR]

## Tip Schimbare
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Cum a fost testat?
[Descrie testele făcute]

## Checklist
- [ ] Codul urmează style guidelines
- [ ] Am făcut self-review
- [ ] Am comentat codul complex
- [ ] Am actualizat documentația
- [ ] Schimbările nu generează warnings
- [ ] Am adăugat teste
- [ ] Toate testele trec

## Screenshots
[Dacă este cazul]

## Issues Rezolvate
Fixes #123
```

### 🎯 Aria de Interes

Ne dorim contribuții în special pentru:

1. **Optimizări Performanță**
   - Reducere timp procesare
   - Optimizare memorie
   - Paralelizare

2. **Suport Limbi Noi**
   - Extindere pentru alte limbi
   - Îmbunătățiri pentru limba română

3. **Strategii OCR Noi**
   - Algoritmi preprocessing
   - Metode post-processing
   - ML/AI integration

4. **UI/UX Improvements**
   - Design modern
   - Funcționalități noi
   - Accessibilitate

5. **Documentație**
   - Tutoriale video
   - Exemple practice
   - Traduceri

---

## 🇬🇧 Contribution Guide - English

### 📋 How Can I Contribute?

There are several ways you can contribute:

1. **Bug Reports** 🐛
2. **Feature Suggestions** 💡
3. **Code Improvements** 🔧
4. **Documentation** 📚
5. **Translations** 🌐
6. **Tests and Examples** ✅

### 🐛 Bug Reports

When reporting a bug, please include:

- **Clear descriptive title**
- **Steps to reproduce** - exactly what you did
- **Expected behavior** - what should happen
- **Actual behavior** - what actually happened
- **Screenshots** - if relevant
- **System information**:
  - Python version
  - Tesseract version
  - Operating system
  - App version (V1/V2/V3)

### 💡 Feature Suggestions

For new feature suggestions:

1. **Check** if the feature isn't already in development
2. **Clearly describe** what you want to add
3. **Explain why** it's useful
4. **Give examples** of usage
5. **Consider impact** on performance

### 🔧 Code Contributions

#### Git Workflow

1. **Fork** the repository
2. **Clone** your fork
3. **Create branch** for your feature:
   ```bash
   git checkout -b feature/feature-name
   # or
   git checkout -b fix/bug-name
   ```
4. **Commit** changes:
   ```bash
   git commit -m "Add: clear description of what you added"
   git commit -m "Fix: bug description fixed"
   ```
5. **Push** to fork:
   ```bash
   git push origin feature/feature-name
   ```
6. **Open Pull Request** on main repository

### 🎯 Areas of Interest

We especially welcome contributions for:

1. **Performance Optimizations**
2. **New Language Support**
3. **New OCR Strategies**
4. **UI/UX Improvements**
5. **Documentation**

---

## 📞 Contact

- Issues: [GitHub Issues](https://github.com/yourusername/ocr-romanian-advanced/issues)
- Discussions: [GitHub Discussions](https://github.com/yourusername/ocr-romanian-advanced/discussions)

---

**Mulțumim pentru contribuție! 🙏**

**Thank you for contributing! 🙏**

