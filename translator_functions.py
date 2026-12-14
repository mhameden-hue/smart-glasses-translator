# AI Disclosure: Parts of this code were developed and debugged with the assistance of Google Gemini.
import json
import io
import os
import tempfile
import pyttsx3
import speech_recognition as sr
from gtts import gTTS
from deep_translator import GoogleTranslator, MyMemoryTranslator



OFFLINE_BACKUP = {
    "hyvää iltaa, mitä kuuluu?": "Good evening, how are you?",
    "kiitos paljon avusta!": "Thank you very much for the help!",
    "kiitos": "Thank you",
    "moi": "Hi",
    "hello": "Hei",
    "thank you": "Kiitos"
}


# Function to translate text between Finnish and English
def translate_text(text, direction):
    clean_text = text.strip()
    lower_text = clean_text.lower()

    if lower_text in OFFLINE_BACKUP:
        return OFFLINE_BACKUP[lower_text]

    if direction == "Finnish -> English":
        g_src, g_tgt = "fi", "en"
        m_src, m_tgt = "fi-FI", "en-GB"
    else:
        g_src, g_tgt = "en", "fi"
        m_src, m_tgt = "en-GB", "fi-FI"

    try:
        translator = GoogleTranslator(source=g_src, target=g_tgt)
        return translator.translate(clean_text)
    except Exception:
        try:
            backup_translator = MyMemoryTranslator(source=m_src, target=m_tgt)
            return backup_translator.translate(clean_text)
        except Exception:
            return f"[Offline Demo] {clean_text}"


# Function to convert recorded audio into text
def speech_to_text(audio_bytes, direction):
    recognizer = sr.Recognizer()
    lang_code = "fi-FI" if direction == "Finnish -> English" else "en-US"

    try:
        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            audio_data = recognizer.record(source)
            return recognizer.recognize_google(audio_data, language=lang_code)
    except Exception:
        return ""


# Function to convert translated text into speech (MP3/WAV bytes)
def text_to_speech(text, direction):
    target_lang = "en" if direction == "Finnish -> English" else "fi"
    try:
        tts = gTTS(text=text, lang=target_lang)
        mp3_fp = io.BytesIO()
        tts.write_to_fp(mp3_fp)
        mp3_fp.seek(0)
        return mp3_fp.read()
    except Exception:
        # Offline Windows speech backup if gTTS fails
        try:
            engine = pyttsx3.init()
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                temp_path = tmp_file.name
            engine.save_to_file(text, temp_path)
            engine.runAndWait()
            with open(temp_path, "rb") as f:
                audio_data = f.read()
            os.remove(temp_path)
            return audio_data
        except Exception:
            return None


# Function to load translation history from a JSON file
def load_history(filename):
    try:
        file = open(filename, "r", encoding="utf-8")
        content = file.read()
        file.close()
        return json.loads(content)
    except FileNotFoundError:
        return []


# Function to save translation history into a JSON file
def save_history(filename, history_list):
    json_text = json.dumps(history_list, indent=4, ensure_ascii=False)
    file = open(filename, "w", encoding="utf-8")
    file.write(json_text)
    file.close()


# Function to count translations by direction for statistics
def count_translations(history_list):
    fi_to_en = 0
    en_to_fi = 0

    for item in history_list:
        if item["direction"] == "Finnish -> English":
            fi_to_en = fi_to_en + 1
        else:
            en_to_fi = en_to_fi + 1

    return {
        "Finnish -> English": fi_to_en,
        "English -> Finnish": en_to_fi
    }