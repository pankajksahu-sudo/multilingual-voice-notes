"""Multilingual Voice Notes for Travelers — Streamlit app.

Translate text into a target language via Gemini, then convert the
translation into speech via gTTS, and let the user play/download the audio.
"""

import streamlit as st
from dotenv import load_dotenv

from config.languages import get_display_names, get_language_by_display_name
from services.file_extractor import FileExtractionError, extract_text_from_file
from services.translator import TranslationError, translate
from services.tts import SpeechSynthesisError, synthesize

load_dotenv()

st.set_page_config(page_title="Multilingual Voice Notes", page_icon="🗣️")

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        div[data-testid="stVerticalBlock"] {
            gap: 0.6rem;
        }
        div[data-testid="stForm"] div[data-testid="stVerticalBlock"] {
            gap: 0.4rem;
        }
        hr {
            margin: 0.6rem 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🗣️ Multilingual Voice Notes for Travelers")
st.caption(
    "Type a phrase, translate it, and get an audio clip you can play or "
    "download — handy for asking directions, ordering food, and more."
)

language_names = get_display_names()

if "translation_text" not in st.session_state:
    st.session_state["translation_text"] = ""
if "uploader_key" not in st.session_state:
    st.session_state["uploader_key"] = 0

if st.button("🧹 Clear all"):
    st.session_state["translation_text"] = ""
    st.session_state.pop("last_uploaded_name", None)
    st.session_state.pop("translated_text", None)
    st.session_state.pop("audio_bytes", None)
    st.session_state.pop("audio_lang_code", None)
    st.session_state["uploader_key"] += 1
    st.rerun()

st.markdown("**Option A: Upload a file**")
uploaded_file = st.file_uploader(
    "Upload a .txt, .pdf, .csv, or .xlsx file to extract text for translation",
    type=["txt", "pdf", "csv", "xlsx", "xls"],
    key=f"uploader_{st.session_state['uploader_key']}",
)

if uploaded_file is not None and st.session_state.get("last_uploaded_name") != uploaded_file.name:
    try:
        extracted_text, was_truncated = extract_text_from_file(uploaded_file)
        st.session_state["translation_text"] = extracted_text
        st.session_state["last_uploaded_name"] = uploaded_file.name
        st.success(f"Extracted text from '{uploaded_file.name}'.")
        if was_truncated:
            st.warning("The extracted text was long and has been truncated to the first 20,000 characters.")
    except FileExtractionError as exc:
        st.error(f"Could not process file: {exc}")

st.markdown("**Option B: Type or edit text directly**")

with st.form("translate_form"):
    text_input = st.text_area(
        "Enter your phrase (or review/edit text extracted from an uploaded file)",
        height=150,
        placeholder="e.g. Where is the nearest train station?",
        key="translation_text",
    )

    col1, col2 = st.columns(2)
    with col1:
        source_choice = st.selectbox(
            "Source language",
            options=["Auto-detect"] + language_names,
            index=0,
        )
    with col2:
        target_choice = st.selectbox(
            "Translate to",
            options=language_names,
            index=language_names.index("Hindi") if "Hindi" in language_names else 0,
        )

    submitted = st.form_submit_button("Translate & Speak")

if submitted:
    if not text_input.strip():
        st.warning("Please enter some text to translate.")
    else:
        source_lang_name = "auto-detect" if source_choice == "Auto-detect" else source_choice
        target_lang = get_language_by_display_name(target_choice)

        translated_text = None
        with st.spinner("Translating..."):
            try:
                translated_text = translate(
                    text=text_input,
                    target_lang_name=target_lang["gemini_name"],
                    source_lang_name=source_lang_name,
                )
            except TranslationError as exc:
                st.error(f"Translation failed: {exc}")

        if translated_text:
            st.session_state["translated_text"] = translated_text

            audio_bytes = None
            with st.spinner("Generating audio..."):
                try:
                    audio_bytes = synthesize(translated_text, target_lang["gtts_code"])
                except SpeechSynthesisError as exc:
                    st.error(f"Audio generation failed: {exc}")

            if audio_bytes:
                st.session_state["audio_bytes"] = audio_bytes
                st.session_state["audio_lang_code"] = target_lang["gtts_code"]

if st.session_state.get("translated_text"):
    st.markdown("**Translation**")
    st.write(st.session_state["translated_text"])

if st.session_state.get("audio_bytes"):
    st.markdown("**Audio**")
    st.audio(st.session_state["audio_bytes"], format="audio/mp3")
    st.download_button(
        label="Download audio (.mp3)",
        data=st.session_state["audio_bytes"],
        file_name=f"voice_note_{st.session_state.get('audio_lang_code', 'output')}.mp3",
        mime="audio/mpeg",
    )

st.divider()
st.caption("Powered by Google Gemini (translation) and gTTS (speech synthesis).")
