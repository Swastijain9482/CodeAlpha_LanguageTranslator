import streamlit as st
import requests

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.write("Enter text, choose languages, and translate it.")

LANGUAGES = {
    "Auto Detect": "autodetect",
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh",
    "Arabic": "ar",
    "Bengali": "bn",
    "Urdu": "ur",
    "Punjabi": "pa",
    "Tamil": "ta",
    "Telugu": "te",
    "Marathi": "mr",
    "Gujarati": "gu",
}

left, right = st.columns(2)
with left:
    source_name = st.selectbox("Source language", list(LANGUAGES), index=0)
with right:
    target_name = st.selectbox("Target language", list(LANGUAGES), index=1)

text_to_translate = st.text_area(
    "Enter your text",
    height=150,
    placeholder="Type something here..."
)

if st.button("Translate", type="primary"):
    if not text_to_translate.strip():
        st.warning("Please enter some text first.")
    elif LANGUAGES[target_name] == "autodetect":
        st.warning("Please choose a target language other than Auto Detect.")
    else:
        try:
            response = requests.get(
                "https://api.mymemory.translated.net/get",
                params={
                    "q": text_to_translate,
                    "langpair": (
                        f"{LANGUAGES[source_name]}|{LANGUAGES[target_name]}"
                    )
                },
                timeout=20
            )
            response.raise_for_status()
            data = response.json()
            translated = data.get("responseData", {}).get("translatedText")

            if translated:
                st.subheader("Translated text")
                st.success(translated)
                st.caption("Translation provided by the MyMemory Translation API.")
            else:
                st.error("The API did not return a translation. Please try again.")
        except requests.RequestException:
            st.error(
                "Could not connect to the translation service. "
                "Check your internet connection and try again."
            )
        except (ValueError, KeyError):
            st.error("The translation service returned an unexpected response.")
