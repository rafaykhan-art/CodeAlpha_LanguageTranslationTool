"""CodeAlpha Task 1 — Language Translation Tool.

Uses free translation APIs through the `translators` library
(Google Translate first, Bing as fallback). No API key, no training
data, no GPU needed.

Run the web UI with:
    streamlit run app.py

Or translate from the command line:
    python translator.py "Hello, how are you?" en ur
"""

import translators as ts


# Language name -> ISO code
LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Urdu": "ur",
    "Hindi": "hi",
    "Arabic": "ar",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Turkish": "tr",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Dutch": "nl",
    "Persian": "fa",
    "Bengali": "bn",
    "Punjabi": "pa",
}


def translate_text(text, source="auto", target="ur"):
    """Translate `text` from `source` language to `target` language.

    Tries Google first, then Bing if Google fails (e.g. rate limit).
    Returns the translated string. Raises ValueError on empty input.
    """
    if not text or not text.strip():
        raise ValueError("Please enter some text to translate.")
    text = text.strip()
    if source == target and source != "auto":
        return text

    last_error = None
    for engine in ("google", "bing"):
        try:
            result = ts.translate_text(
                text, translator=engine, from_language=source, to_language=target
            )
            if result and result.strip():
                return result.strip()
        except Exception as e:  # noqa: BLE001 - try the next engine
            last_error = e
    raise RuntimeError(
        "Translation failed on both Google and Bing. "
        "Check your internet connection and try again."
    ) from last_error


def main():
    import sys

    if len(sys.argv) < 2:
        print("Usage: python translator.py \"text to translate\" [source] [target]")
        print("Example: python translator.py \"Hello, how are you?\" en ur")
        sys.exit(1)

    text = sys.argv[1]
    source = sys.argv[2] if len(sys.argv) > 2 else "auto"
    target = sys.argv[3] if len(sys.argv) > 3 else "ur"
    print(translate_text(text, source=source, target=target))


if __name__ == "__main__":
    main()
