"""Translation service backed by the Gemini API."""

import os

from google import genai

_DEFAULT_MODEL = "gemini-flash-latest"


class TranslationError(Exception):
    """Raised when the Gemini API call fails or returns an unusable response."""


def _get_client_and_model():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise TranslationError(
            "GEMINI_API_KEY is not set. Add it to your .env file."
        )
    client = genai.Client(api_key=api_key)
    model_name = os.environ.get("GEMINI_MODEL", _DEFAULT_MODEL)
    return client, model_name


def translate(text: str, target_lang_name: str, source_lang_name: str = "auto-detect") -> str:
    """Translate `text` into `target_lang_name` using Gemini.

    Returns the translated text only (no commentary, quotes, or explanations).
    """
    if not text or not text.strip():
        raise TranslationError("Input text is empty.")

    prompt = (
        f"Translate the following text into {target_lang_name}.\n"
        f"Source language: {source_lang_name}.\n"
        "Return ONLY the translated text, with no explanations, notes, "
        "quotation marks, or language labels.\n\n"
        f"Text:\n{text.strip()}"
    )

    try:
        client, model_name = _get_client_and_model()
        response = client.models.generate_content(model=model_name, contents=prompt)
        translated = (response.text or "").strip()
    except TranslationError:
        raise
    except Exception as exc:
        raise TranslationError(f"Gemini translation failed: {exc}") from exc

    if not translated:
        raise TranslationError("Gemini returned an empty translation.")

    return translated
