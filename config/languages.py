"""Curated list of languages supported by both the Gemini translator and gTTS.

Each entry maps a human-readable display name to:
- gemini_name: the language name used in the Gemini translation prompt
- gtts_code:   the language code gTTS expects for speech synthesis
"""

LANGUAGES = [
    {"display_name": "English", "gemini_name": "English", "gtts_code": "en"},
    {"display_name": "Hindi", "gemini_name": "Hindi", "gtts_code": "hi"},
    {"display_name": "Spanish", "gemini_name": "Spanish", "gtts_code": "es"},
    {"display_name": "French", "gemini_name": "French", "gtts_code": "fr"},
    {"display_name": "German", "gemini_name": "German", "gtts_code": "de"},
    {"display_name": "Italian", "gemini_name": "Italian", "gtts_code": "it"},
    {"display_name": "Portuguese", "gemini_name": "Portuguese", "gtts_code": "pt"},
    {"display_name": "Japanese", "gemini_name": "Japanese", "gtts_code": "ja"},
    {"display_name": "Korean", "gemini_name": "Korean", "gtts_code": "ko"},
    {"display_name": "Chinese (Simplified)", "gemini_name": "Chinese (Simplified)", "gtts_code": "zh-CN"},
    {"display_name": "Arabic", "gemini_name": "Arabic", "gtts_code": "ar"},
    {"display_name": "Russian", "gemini_name": "Russian", "gtts_code": "ru"},
    {"display_name": "Bengali", "gemini_name": "Bengali", "gtts_code": "bn"},
    {"display_name": "Tamil", "gemini_name": "Tamil", "gtts_code": "ta"},
    {"display_name": "Telugu", "gemini_name": "Telugu", "gtts_code": "te"},
    {"display_name": "Marathi", "gemini_name": "Marathi", "gtts_code": "mr"},
    {"display_name": "Dutch", "gemini_name": "Dutch", "gtts_code": "nl"},
    {"display_name": "Turkish", "gemini_name": "Turkish", "gtts_code": "tr"},
    {"display_name": "Vietnamese", "gemini_name": "Vietnamese", "gtts_code": "vi"},
    {"display_name": "Indonesian", "gemini_name": "Indonesian", "gtts_code": "id"},
]


def get_display_names():
    return [lang["display_name"] for lang in LANGUAGES]


def get_language_by_display_name(display_name):
    for lang in LANGUAGES:
        if lang["display_name"] == display_name:
            return lang
    raise ValueError(f"Unknown language: {display_name}")
