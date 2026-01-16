# Ghid Complet de Instalare - Quiz IA

## Cerințe Sistem

- **Python**: 3.9 sau mai nou
- **RAM**: minim 4GB (recomandat 8GB pentru modele ML)
- **Spațiu disc**: ~2GB (pentru modele Sentence Transformer și spaCy)

---

## Windows

### 1. Instalare Python

```cmd
# Descarcă Python de la https://www.python.org/downloads/
# La instalare, bifează "Add Python to PATH"

# Verifică instalarea
python --version
```

### 2. Creează și activează Virtual Environment

```cmd
în root la proiect

# Creează venv
python -m venv venv

# Activează venv (CMD)
venv\Scripts\activate

# SAU pentru PowerShell
venv\Scripts\Activate.ps1
```

### 3. Instalează dependențele

```cmd
# Upgrade pip
python -m pip install --upgrade pip

# Instalează requirements
pip install -r requirements.txt

# Instalează spaCy cu model românesc
pip install spacy
python -m spacy download ro_core_news_sm
```

### 4. Configurare cache HuggingFace (opțional)

Dacă ai spațiu limitat pe C:, setează cache-ul pe alt drive:

```cmd
# Setează variabilă de mediu (permanent)
setx HF_HOME "D:\hf_cache"

# SAU temporar (doar pentru sesiunea curentă)
set HF_HOME=D:\hf_cache
```

### 5. Pornește aplicația

```cmd
# Asigură-te că venv e activat
venv\Scripts\activate

# Pornește serverul
python app.py
```

Deschide browser-ul la: **http://127.0.0.1:5000**

### Troubleshooting Windows

```cmd
# Eroare: "python not found"
# Soluție: Reinstalează Python cu "Add to PATH" bifat

# Eroare: "cannot be loaded because running scripts is disabled"
# Soluție PowerShell (ca Administrator):
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Eroare: spațiu insuficient pentru modele
# Soluție: Setează HF_HOME pe alt drive (vezi pasul 4)
```

---

## Linux (Ubuntu/Debian)

### 1. Instalare Python și dependențe sistem

```bash
# Update sistem
sudo apt update && sudo apt upgrade -y

# Instalează Python și pip
sudo apt install python3 python3-pip python3-venv -y

# Verifică versiunea
python3 --version
```

### 2. Creează și activează Virtual Environment

```bash
cd ~/AI_Project/app

# Creează venv
python3 -m venv venv

# Activează venv
source venv/bin/activate
```

### 3. Instalează dependențele

```bash
# Upgrade pip
pip install --upgrade pip

# Instalează requirements
pip install -r requirements.txt

# Instalează spaCy cu model românesc
pip install spacy
python -m spacy download ro_core_news_sm
```

### 4. Configurare cache HuggingFace (opțional)

```bash
# Adaugă în ~/.bashrc sau ~/.zshrc
echo 'export HF_HOME="$HOME/.cache/huggingface"' >> ~/.bashrc
source ~/.bashrc
```

### 5. Pornește aplicația

```bash
# Asigură-te că venv e activat
source venv/bin/activate

# Pornește serverul
python app.py
```

Deschide browser-ul la: **http://127.0.0.1:5000**

### Troubleshooting Linux

```bash
# Eroare: "No module named pip"
sudo apt install python3-pip

# Eroare: "error: externally-managed-environment"
# Soluție: Folosește venv (vezi pasul 2) sau:
pip install --break-system-packages -r requirements.txt

# Eroare permisiuni
chmod +x app.py
```

---

## macOS

### 1. Instalare Python (cu Homebrew)

```bash
# Instalează Homebrew (dacă nu e instalat)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Instalează Python
brew install python@3.11

# Verifică versiunea
python3 --version
```

### 2. Creează și activează Virtual Environment

```bash
cd ~/AI_Project/app

# Creează venv
python3 -m venv venv

# Activează venv
source venv/bin/activate
```

### 3. Instalează dependențele

```bash
# Upgrade pip
pip install --upgrade pip

# Instalează requirements
pip install -r requirements.txt

# Instalează spaCy cu model românesc
pip install spacy
python -m spacy download ro_core_news_sm
```

### 4. Configurare cache HuggingFace (opțional)

```bash
# Adaugă în ~/.zshrc (sau ~/.bash_profile pentru bash)
echo 'export HF_HOME="$HOME/.cache/huggingface"' >> ~/.zshrc
source ~/.zshrc
```

### 5. Pornește aplicația

```bash
# Asigură-te că venv e activat
source venv/bin/activate

# Pornește serverul
python app.py
```

Deschide browser-ul la: **http://127.0.0.1:5000**

### Troubleshooting macOS

```bash
# Eroare: "command not found: python"
# Soluție: Folosește python3 în loc de python

# Eroare cu certificate SSL
pip install --upgrade certifi
/Applications/Python\ 3.x/Install\ Certificates.command

# Eroare: "No module named '_sqlite3'"
brew install sqlite3
brew reinstall python@3.11
```

---

## Verificare Instalare

După pornirea serverului, verifică în terminal că vezi:

```
spaCy: Model românesc (ro_core_news_sm) încărcat
Sentence Transformer încărcat: paraphrase-multilingual-MiniLM-L12-v2
 * Running on http://127.0.0.1:5000
```

### Test funcționalitate

1. Deschide http://127.0.0.1:5000
2. Click pe "Teorie" → "Învață"
3. Apasă "Arată răspunsul"
4. Verifică că "Concepte cheie" afișează cu diacritice (ă, â, î, ș, ț)

---

## Fișier requirements.txt

Asigură-te că `requirements.txt` conține:

```
flask>=2.0
numpy>=1.21
sentence-transformers>=2.2
spacy>=3.5
torch>=1.9
transformers>=4.20
xhtml2pdf>=0.2.11
```

**Notă:** `xhtml2pdf` este necesar pentru funcția de **Export PDF** cu text selectabil.

---

## Structura Proiectului

```
AI_Project/
└── app/
    ├── app.py                 # Aplicația Flask principală
    ├── requirements.txt       # Dependențe Python
    ├── data/
    │   └── course_questions.json   # Baza de întrebări
    ├── templates/
    │   ├── index.html
    │   ├── theory.html
    │   └── ...
    ├── utils/
    │   ├── answer_checker.py  # Verificare răspunsuri
    │   ├── embeddings.py      # Sentence Transformer
    │   └── normalizer.py      # Normalizare text + spaCy
    ├── questions/
    │   └── theory_manager.py  # Manager întrebări teorie
    └── scripts/
        └── add_display_concepts.py  # Script diacritice
```

---

## Comenzi Utile

```bash
# Activare venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows CMD

# Dezactivare venv
deactivate

# Reinstalare dependențe
pip install -r requirements.txt --force-reinstall

# Verificare modele instalate
python -c "import spacy; print(spacy.load('ro_core_news_sm').meta['name'])"
python -c "from sentence_transformers import SentenceTransformer; print('OK')"

# Curățare cache pip
pip cache purge

# Actualizare dependențe
pip install --upgrade -r requirements.txt
```

---

## Regenerare Embeddings (IMPORTANT!)

După orice modificare în `data/course_questions.json`, trebuie regenerate embeddings-urile:

```bash
# Cu venv activat:
python scripts/precompute.py
```

Output așteptat:
```
==================================================
PRECOMPUTE EMBEDDINGS
==================================================
Incarcare data/course_questions.json...
   XXX variatii din 57 intrebari
Incarcare model paraphrase-multilingual-MiniLM-L12-v2...
Calculare embeddings...
Salvat: data/embeddings.pkl (X.X MB)
GATA! Poti porni aplicatia.
```

**Când trebuie rulat:**
- După modificarea întrebărilor în JSON
- După adăugarea de noi întrebări
- După modificarea `question_variations`

---

## Prima Rulare (Download Modele)

La prima pornire, aplicația descarcă automat:

1. **Sentence Transformer** (~500MB): `paraphrase-multilingual-MiniLM-L12-v2`
2. **spaCy model** (~15MB): `ro_core_news_sm`

Acest proces poate dura 2-5 minute în funcție de conexiunea la internet.

---

## Probleme Frecvente

| Problemă | Soluție |
|----------|---------|
| `ModuleNotFoundError: No module named 'X'` | `pip install X` |
| Modele nu se încarcă | Verifică conexiunea la internet |
| Spațiu insuficient | Setează `HF_HOME` pe alt drive |
| Server nu pornește | Verifică că portul 5000 e liber |
| Diacritice nu apar | Repornește serverul + Ctrl+F5 în browser |
| Răspunsuri lente prima dată | Normal - modelele se încarcă în memorie |

---

## Contact & Suport

Pentru probleme sau întrebări, verifică:
1. Că toate dependențele sunt instalate corect
2. Că venv-ul este activat
3. Mesajele de eroare din terminal
