# Language Translation Tool — CodeAlpha AI Internship, Task 1

**Student:** Abdul Rafay khan · **Student ID:** CA/DF1/485583
**Internship:** Artificial Intelligence, 10 December 2026 – 10 January 2027

A simple tool: type text, pick a source and a target language, get the
translation. It uses free Google Translate / Bing translation through the
`translators` Python library — no API key, no training data, no GPU.
(Google is tried first, Bing is the automatic fallback if Google is
rate-limited.)

## Features

- Text input with source/target language dropdowns (18 languages + Auto Detect)
- Swap-languages button
- Translated text shown clearly, with copy (code block) and download (.txt)
- Command-line mode as well as a web UI

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

Web UI:

```bash
streamlit run app.py
```

Then open the URL Streamlit prints (usually http://localhost:8501).

Command line:

```bash
python translator.py "Hello, how are you?" en ur
# آپ کیسے ہیں؟
```

## Files

- `app.py` — Streamlit web UI
- `translator.py` — translation logic (`translate_text` function) + CLI
- `requirements.txt` — dependencies
- `test_translation.py` — quick test (English → Urdu, Urdu → English)

## Submission

- GitHub repo name: `CodeAlpha_LanguageTranslationTool`
- LinkedIn video explanation tagging @CodeAlpha
- Submit via the official form: https://forms.gle/b5CZbqTRLzC2tkZA9
