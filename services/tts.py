"""Text-to-speech service backed by gTTS."""

import io

from gtts import gTTS


class SpeechSynthesisError(Exception):
    """Raised when speech synthesis fails."""


def synthesize(text: str, lang_code: str) -> bytes:
    """Convert `text` into speech audio (mp3 bytes) for the given gTTS language code."""
    if not text or not text.strip():
        raise SpeechSynthesisError("Input text is empty.")

    try:
        tts = gTTS(text=text.strip(), lang=lang_code)
        buffer = io.BytesIO()
        tts.write_to_fp(buffer)
        buffer.seek(0)
        return buffer.read()
    except Exception as exc:
        raise SpeechSynthesisError(f"Speech synthesis failed: {exc}") from exc
