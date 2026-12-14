"""Streamlit web UI for CodeAlpha Task 1 — Language Translation Tool.

Run with:  streamlit run app.py
Then open the local URL Streamlit prints (usually http://localhost:8501).
"""

import streamlit as st

from translator import LANGUAGES, translate_text

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.write("CodeAlpha AI Internship — Task 1 · Abdul Rafay khan (CA/DF1/485583)")

# Language selection
col1, col2, col3 = st.columns([4, 1, 4])
with col1:
    source_name = st.selectbox("Source language", list(LANGUAGES.keys()), index=1)
with col3:
    target_name = st.selectbox("Target language", list(LANGUAGES.keys()), index=2)
with col2:
    st.write("")
    st.write("")
    if st.button("⇄ Swap"):
        st.session_state["source"], st.session_state["target"] = target_name, source_name
        st.rerun()

source = LANGUAGES[source_name]
target = LANGUAGES[target_name]

# Text input
text = st.text_area(
    "Enter text to translate",
    height=140,
    placeholder="Type or paste text here… e.g. Hello, how are you?",
)
st.caption(f"{len(text)} characters")

# Translate
if st.button("Translate", type="primary"):
    if not text.strip():
        st.warning("Please enter some text first.")
    elif source == target and source != "auto":
        st.info("Source and target are the same — nothing to translate.")
    else:
        with st.spinner("Translating…"):
            try:
                result = translate_text(text, source=source, target=target)
            except Exception as e:  # network / API error
                st.error(f"Translation failed: {e}")
                st.info("Check your internet connection and try again.")
            else:
                st.subheader("Translation")
                st.success(result)
                st.code(result, language=None)  # easy to copy
                st.download_button(
                    "Download translation (.txt)",
                    data=result,
                    file_name="translation.txt",
                    mime="text/plain",
                )

st.divider()
st.caption(
    "Powered by Google Translate / Bing via the free translators library — "
    "no API key needed. Source: Artificial Intelligence Tasks & Instructions — CodeAlpha M1.pdf"
)
