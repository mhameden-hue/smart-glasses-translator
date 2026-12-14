# Smart Glasses AI Translator

A modular two-way voice and text translator application (Finnish <-> English) designed for smart glasses interfaces, built with Python and Streamlit.

## Features
- **Live Two-Way Translation:** Translates text between Finnish and English (`Finnish -> English` and `English -> Finnish`) with primary/backup translation engines and an offline dictionary fallback.
- **Voice Input & Audio Output:** Supports speech-to-text (`st.audio_input` + `SpeechRecognition`) and text-to-speech (`gTTS` with offline `pyttsx3` fallback).
- **Conversation History:** Automatically saves all translations into a local `history.json` file.
- **Statistics & Visualization:** Displays a bar chart comparing translations per direction and allows clearing history.

## Project Structure
- `main.py`: Handles the Streamlit GUI, sidebar navigation (2 views), audio input/output, and bar chart visualization.
- `translator_functions.py`: Contains modular functions for translation (`translate_text`), speech processing (`speech_to_text`, `text_to_speech`), and file operations (`load_history`, `save_history`).
- `requirements.txt`: Lists the required Python packages.
- `history.json`: Auto-generated JSON file storing translation records.

## Technologies Used
- **Python 3+**
- **Streamlit** (GUI, audio I/O, and bar chart)
- **deep-translator** (`GoogleTranslator` & `MyMemoryTranslator`)
- **gTTS & SpeechRecognition** (Voice synthesis and recognition)
- **JSON** (Local data storage)

## Installation

1. Clone the repository:
   git clone https://github.com/mhameden-hue/smart-glasses-translator.git
   cd smart-glasses-translator

2. Install the required packages:
   pip install -r requirements.txt

## How to Run

Run the application using Streamlit:
   python -m streamlit run main.py

