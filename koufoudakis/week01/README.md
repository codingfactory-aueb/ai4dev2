# AI for Developers: κώδικας 1ης εβδομάδας

## Προετοιμασία πριν από τη 2η διάλεξη

Για κάθε αρχείο `.py` υπάρχει ένα `.txt` με το ίδιο όνομα: τι κάνει και πώς το τρέχετε.

## 1. Εργαλεία

Αναλυτικές οδηγίες για Windows 11 και Linux: [INSTALL.md](../INSTALL.md) στο repository του μαθήματος. Σύντομα:

| Εργαλείο | Windows 11 (PowerShell) | Linux (Ubuntu/Debian) |
|---|---|---|
| Python 3.13 (Linux: 3.11+) | `winget install -e --id Python.Python.3.13` | `sudo apt install python3 python3-venv python3-pip` |
| PyCharm | `winget install -e --id JetBrains.PyCharm` | `sudo snap install pycharm --classic` |
| Ollama | `winget install -e --id Ollama.Ollama` | `curl -fsSL https://ollama.com/install.sh \| sh` |

Τοπικά μοντέλα που χρειάζεται αυτή η εβδομάδα (μία φορά):

```
ollama pull gemma3:4b
ollama pull llama3.2:1b
```

Στα Windows, αν το `python` ανοίγει το Microsoft Store: Ρυθμίσεις → Εφαρμογές → Ρυθμίσεις για προχωρημένους → Ψευδώνυμα εκτέλεσης εφαρμογών, και κλείστε τα python.exe / python3.exe.

## 2. Στήσιμο στο PyCharm (μία φορά για αυτή την εβδομάδα)

Ένας φάκελος για όλο το μάθημα, **εκτός** Google Drive/OneDrive (`C:\ai4dev` ή `~/ai4dev`). Αντιγράψτε αυτόν τον φάκελο μέσα του ως `week01`. Κάθε εβδομάδα είναι χωριστό project του PyCharm με το δικό της εικονικό περιβάλλον (`.venv`).

1. PyCharm → **File → Open** → `C:\ai4dev\week01` (ή `~/ai4dev/week01`) → **Trust Project**.
2. Στο μήνυμα που εμφανίζεται: **Create a virtual environment using requirements.txt**. Location: `C:\ai4dev\week01\.venv`, Base interpreter: Python 3.13, τύπος **Virtualenv** (όχι uv ή conda) → OK. Τα πακέτα εγκαθίστανται μόνα τους (μπάρα κάτω δεξιά).
3. Αν δεν εμφανιστεί το μήνυμα: κάτω δεξιά, πάνω στον interpreter → **Add Interpreter… → Add Local Interpreter… → Virtualenv** → OK, και μετά ανοίξτε το `requirements.txt` και πατήστε **Install requirements**.

Έλεγχος, στο **Terminal** του PyCharm (Alt+F12). Η γραμμή πρέπει να ξεκινά με `(.venv)`:

```
python -c "import sys; print(sys.prefix)"      # πρέπει να δείχνει …week01\.venv
python check.py
```

Αν λείπει το `(.venv)`: Settings → Tools → Terminal → τσεκ **Activate virtualenv** και νέο tab. Στα Windows, αν βγει σφάλμα για «execution policy»: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

## 3. Κλειδιά API (.env)

1. Κλειδί Anthropic: platform.claude.com → Settings → API keys → Create key. Χρειάζεται υπόλοιπο σε credits (Billing). Βάλτε και όριο δαπάνης.
2. Αντιγράψτε το `.env.example` ως `.env` στον **γονικό** φάκελο (`C:\ai4dev\.env` ή `~/ai4dev/.env`). Τα scripts κάθε εβδομάδας το βρίσκουν εκεί.
   - Windows: `copy .env.example ..\.env` και μετά `notepad ..\.env`
   - Linux: `cp .env.example ../.env` και μετά `nano ../.env`
3. Γράψτε το κλειδί μετά το `ANTHROPIC_API_KEY=`, χωρίς κενά και χωρίς εισαγωγικά. Τα υπόλοιπα κλειδιά (OpenAI, Gemini) είναι προαιρετικά.
4. Τρέξτε `python check.py`: δείχνει αν βρήκε κλειδί, ποτέ την τιμή του.

Αν έχετε ήδη `.env` από προηγούμενη εβδομάδα, συγκρίνετε με το `.env.example` και προσθέστε μόνο τις νέες γραμμές.

**Το `.env` δεν μπαίνει ποτέ σε Drive, email, chat ή GitHub, και δεν φαίνεται ποτέ στην οθόνη.** Αν διαρρεύσει, ακυρώστε το κλειδί αμέσως από την κονσόλα.

## 4. Τα αρχεία της εβδομάδας

1. Python 3.13 (python.org, με «Add python.exe to PATH») και PyCharm (jetbrains.com/pycharm, δωρεάν οι βασικές λειτουργίες).
2. Αντιγράψτε τον φάκελο στο `C:\ai4dev\week01` (εκτός Google Drive). Στο PyCharm: **File → Open** → `C:\ai4dev\week01` → **Trust Project** → **Create a virtual environment using requirements.txt** (Location `C:\ai4dev\week01\.venv`, Python 3.13, τύπος **Virtualenv**). Τα πακέτα εγκαθίστανται μόνα τους. Τις εντολές τις τρέχετε στο **Terminal** του PyCharm (Alt+F12), όπου η γραμμή ξεκινά με `(.venv)`.

3. Κλειδί API της Anthropic (Claude) από το platform.claude.com, με λίγα $ σε credits και όριο δαπανών. Προαιρετικά Gemini (δωρεάν, αλλά με πολύ χαμηλό ημερήσιο όριο) ή OpenAI.
4. Αντιγράψτε το `.env.example` ως `C:\ai4dev\.env` (στον **γονικό** φάκελο, ένα για όλες τις εβδομάδες) και συμπληρώστε το κλειδί σας: `copy .env.example ..\.env` και `notepad ..\.env`. Τα scripts το βρίσκουν εκεί μόνα τους. Το `.env` είναι ήδη στο `.gitignore`.
5. Ollama από το ollama.com και ένα τοπικό μοντέλο. Το κατεβάζετε από το σπίτι, γιατί είναι μερικά GB:

   ```bash
   ollama pull gemma3:4b      # ~3,3 GB, καλή υποστήριξη ελληνικών
   ollama pull llama3.2:1b    # ~1,3 GB, για laptop με λίγη μνήμη
   ```

### Τα αρχεία

| Αρχείο | Διάλεξη | Τι δείχνει |
|---|---|---|
| `tokens.py` | 1 | Πόσα tokens χρειάζονται τα ελληνικά σε σχέση με τα αγγλικά |
| `next_token.py` | 1 | Τις πιθανότητες για την επόμενη λέξη (χρειάζεται μοντέλο με logprobs) |
| `chatbot.py` | 1-2 | Chatbot με μνήμη. Μετά από κάθε απάντηση: tokens εισόδου/εξόδου, «σκέψη», cache, χρόνος και κόστος |
| `ask.py` | 2 | Μία κλήση με χρόνο, tokens και κόστος. Με `--local` τρέχει στο Ollama |
| `pythia.py` | 2 | Συνομιλία με μία από τρεις περσόνες: `python pythia.py 1` (Βοηθός), `2` (Πυθία, προεπιλογή), `3` (Senior dev) |
| `temperature.py` | 2 | Η ίδια ερώτηση με temperature 0 και 1 |
| `stream.py` | 2 | Streaming και χρόνος μέχρι την πρώτη λέξη |
| `arena.py` | 2 | Τυφλή σύγκριση μοντέλων με ψηφοφορία |

Τα ονόματα των μοντέλων αλλάζουν συχνά. Αν μια κλήση αποτύχει με "model not found", ελέγξτε το όνομα στη σελίδα του παρόχου και στα docs του LiteLLM (docs.litellm.ai/docs/providers).
