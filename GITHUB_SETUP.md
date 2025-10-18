# 🚀 Ghid Pregătire și Upload pe GitHub

## 📋 Checklist Pre-Upload

### ✅ Ce trebuie să faci înainte de upload:

1. **Verifică fișierele care vor fi urmate pe Git**
```bash
git status
```

2. **Asigură-te că `.gitignore` funcționează**
```bash
# Verifică că nu sunt fișiere mari/binare în lista de commit
git add .
git status
```

3. **Curăță fișierele temporare/nefolosite** (dacă există)

---

## 🎯 Pași pentru Upload pe GitHub

### Pas 1: Creează Repository pe GitHub

1. Mergi pe [github.com](https://github.com)
2. Apasă butonul **"New"** (sau **"+"** → **"New repository"**)
3. Completează:
   - **Repository name**: `ocr-romanian-advanced` (sau alt nume)
   - **Description**: "Advanced OCR system optimized for Romanian text with multi-page PDF support"
   - **Public** sau **Private**: Alege ce preferi
   - **NU** bifa "Initialize with README" (avem deja README.md)
   - **NU** adăuga .gitignore sau license (le avem deja)
4. Apasă **"Create repository"**

### Pas 2: Inițializează Git Local (dacă nu e deja inițializat)

```bash
# Verifică dacă ai Git init deja
git status

# Dacă nu e inițializat, rulează:
git init
```

### Pas 3: Configurează Git (prima dată)

```bash
# Setează numele și email (doar prima dată)
git config --global user.name "Numele Tău"
git config --global user.email "email@example.com"
```

### Pas 4: Adaugă fișierele la Git

```bash
# Adaugă toate fișierele (respectând .gitignore)
git add .

# Verifică ce va fi commis
git status

# Dacă vezi fișiere mari (.dll, .exe) sau traineddata, STOP!
# Acestea ar trebui ignorate de .gitignore
```

### Pas 5: Primul Commit

```bash
# Creează primul commit
git commit -m "Initial commit: Advanced OCR System V3 with Romanian support"
```

### Pas 6: Conectează la GitHub

```bash
# Înlocuiește 'yourusername' cu username-ul tău GitHub
# și 'ocr-romanian-advanced' cu numele repository-ului tău
git remote add origin https://github.com/yourusername/ocr-romanian-advanced.git

# Verifică că remote-ul e setat corect
git remote -v
```

### Pas 7: Push pe GitHub

```bash
# Push branch-ul main (sau master, depinde de Git version)
git branch -M main
git push -u origin main
```

---

## 🔐 Autentificare GitHub

### Opțiunea 1: Personal Access Token (Recomandat)

1. Mergi pe GitHub → **Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)**
2. Apasă **"Generate new token"** → **"Generate new token (classic)"**
3. Dă un nume: `OCR Project`
4. Selectează scope: **`repo`** (toate checkbox-urile de sub repo)
5. Apasă **"Generate token"**
6. **COPIAZĂ token-ul** (nu îl vei mai vedea!)
7. Când faci `git push`, folosește:
   - Username: `username-ul tău GitHub`
   - Password: `token-ul copiat` (NU parola GitHub)

### Opțiunea 2: GitHub CLI (gh)

```bash
# Instalează GitHub CLI de la: https://cli.github.com/

# Autentifică-te
gh auth login

# Urmează pașii interactivi
```

### Opțiunea 3: SSH Keys

```bash
# Generează SSH key
ssh-keygen -t ed25519 -C "email@example.com"

# Adaugă la ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Copiază cheia publică
cat ~/.ssh/id_ed25519.pub

# Adaugă pe GitHub: Settings → SSH and GPG keys → New SSH key
# Apoi folosește URL SSH pentru remote:
git remote set-url origin git@github.com:yourusername/ocr-romanian-advanced.git
```

---

## 📝 Comenzi Git Utile

### Verificare Status
```bash
# Vezi statusul curent
git status

# Vezi diferențele
git diff

# Vezi istoricul commiturilor
git log --oneline
```

### Modificări și Update-uri
```bash
# Adaugă modificări noi
git add .

# Commit modificări
git commit -m "Update: descriere modificare"

# Push pe GitHub
git push
```

### Branch-uri
```bash
# Creează branch nou
git checkout -b feature/new-feature

# Schimbă între branch-uri
git checkout main

# Merge branch
git merge feature/new-feature
```

### Anulare Modificări
```bash
# Anulează modificări în fișier (înainte de add)
git checkout -- filename.py

# Anulează add (înainte de commit)
git reset HEAD filename.py

# Anulează ultimul commit (păstrează modificările)
git reset --soft HEAD~1
```

---

## 🚨 Rezolvare Probleme Comune

### Problema 1: Fișiere mari (>100MB)

```bash
# Dacă ai adăugat din greșeală fișiere mari:
git reset HEAD fisier_mare.dll

# Adaugă la .gitignore
echo "fisier_mare.dll" >> .gitignore

# Sau șterge din Git history (ATENȚIE!)
git filter-branch --tree-filter 'rm -f fisier_mare.dll' HEAD
```

### Problema 2: Remote already exists

```bash
# Șterge remote-ul existent
git remote remove origin

# Adaugă remote-ul corect
git remote add origin https://github.com/yourusername/ocr-romanian-advanced.git
```

### Problema 3: Rejection (non-fast-forward)

```bash
# Dacă GitHub are commits pe care tu nu le ai local:
git pull origin main --rebase

# Sau forțează push (ATENȚIE! Șterge istoricul de pe GitHub)
git push -f origin main
```

### Problema 4: Large files already committed

```bash
# Instalează Git LFS
git lfs install

# Track fișierele mari
git lfs track "*.dll"
git lfs track "*.traineddata"

# Commit .gitattributes
git add .gitattributes
git commit -m "Add Git LFS tracking"
```

---

## 📦 Structura Finală GitHub

După upload, repository-ul va arăta așa:

```
ocr-romanian-advanced/
├── .gitignore
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── requirements.txt
├── requirements_advanced.txt
├── ocr_gui.py
├── ocr_gui_v2.py
├── ocr_gui_v3_optimized.py
├── ocr_advanced.py
├── run_ocr_v2.bat
├── run_ocr_v3_optimized.bat
├── install_poppler_local.ps1
├── install_romanian.ps1
├── test_*.py (toate fișierele de test)
├── *_GUIDE.md (toate ghidurile)
└── ocr2/ (dacă conține fișiere necesare, altfel exclude)
```

---

## 🎨 Personalizare README pentru GitHub-ul Tău

În `README.md`, înlocuiește:

1. **`yourusername`** → username-ul tău GitHub
2. **`your.email@example.com`** → email-ul tău
3. Adaugă screenshot-uri în folder `docs/images/` și link-urile în README

---

## ✨ Extra: GitHub Actions (Opțional)

Creează `.github/workflows/tests.yml` pentru CI/CD:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: windows-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.11'
    - name: Install dependencies
      run: |
        pip install -r requirements_advanced.txt
    - name: Run tests
      run: |
        pytest
```

---

## 🎉 Finalizare

După ce ai urmat toți pașii:

1. ✅ Verifică repository-ul pe GitHub
2. ✅ Testează clone într-un folder nou
3. ✅ Adaugă Topics pe GitHub: `ocr`, `tesseract`, `romanian`, `pdf-processing`, `python`
4. ✅ Adaugă description și website (dacă ai)
5. ✅ Consideră adăugarea unui banner/logo în README

---

**Baftă cu proiectul! 🚀**

Dacă întâmpini probleme, vezi [GitHub Docs](https://docs.github.com/) sau întreabă în [GitHub Community](https://github.community/).

