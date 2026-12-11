# Language Translation Tool

A beginner-friendly language translation web app built with **Python**, **Streamlit**, and the **MyMemory Translation API**.

## Features
- Enter text to translate.
- Choose a source language and a target language.
- Send text to an online translation API.
- Display the translated result.
- Show helpful messages if input is missing or the service is unavailable.

## Requirements
- Python 3.10 or newer
- Internet connection

## Installation and Run
Open a terminal in this project folder and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will show a local address to open in your browser.

## How it works
1. The user enters text and selects languages.
2. The app sends the text and language pair to the MyMemory API.
3. The API returns translated text.
4. Streamlit displays the result.

## Note
This project uses an online API, so an internet connection is required. The API may have usage limits or temporary outages. Review the provider's current terms before public or commercial use.
