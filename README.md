# Multilingual Voice Notes for Travelers

A Streamlit app that translates text using the Gemini API and converts the
translation into speech using gTTS, so you can play or download an audio
clip in your target language.

## Setup

1. Create a virtual environment and activate it:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Add your Gemini API key to `.env` (already created in this folder):
   ```
   GEMINI_API_KEY=your_key_here
   ```
   Get a key from https://aistudio.google.com/apikey if you don't have one.

## Run

```
streamlit run app.py
```

Then open the URL Streamlit prints (usually http://localhost:8501).

## Usage

1. Type/paste a phrase directly, **or** upload a `.txt`, `.pdf`, `.csv`, or `.xlsx` file to auto-extract text (you can still review/edit the extracted text before translating).
2. Choose the source language (or leave as Auto-detect) and the target language.
3. Click "Translate & Speak".
4. Review the translated text, play the generated audio, and download it as an mp3 if needed.

Notes on file upload:
- Extracted text is capped at 20,000 characters; longer files are truncated with a warning.
- CSV/Excel files are flattened row-by-row (all cell values joined) into plain text for translation.

## Project structure

```
Edureka_Capstone_Project/
├── app.py                    # Streamlit UI and orchestration
├── services/
│   ├── translator.py         # Gemini translation wrapper
│   ├── tts.py                 # gTTS speech synthesis wrapper
│   └── file_extractor.py     # txt/pdf/csv/xlsx text extraction
├── config/
│   └── languages.py          # Curated list of supported languages
├── .env                       # Your Gemini API key (not committed)
├── .env.example
├── requirements.txt
└── README.md
```
