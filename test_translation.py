"""Quick test for CodeAlpha Task 1 — Language Translation Tool.

Run:  python test_translation.py
"""

from translator import translate_text


def main():
    cases = [
        ("Hello, how are you?", "en", "ur"),
        ("I am learning Artificial Intelligence.", "en", "ur"),
        ("آپ کیسے ہیں؟", "ur", "en"),
        ("Thank you very much.", "en", "fr"),
    ]
    for text, src, tgt in cases:
        result = translate_text(text, source=src, target=tgt)
        print(f"[{src} -> {tgt}] {text!r}  =>  {result!r}")
        assert result and result.strip(), "empty translation!"
    print("\nAll translation tests passed.")


if __name__ == "__main__":
    main()
