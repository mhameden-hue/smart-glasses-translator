# AI Disclosure: Parts of this code were developed and debugged with the assistance of Google Gemini.
import streamlit as st
from translator_functions import *

HISTORY_FILE = "history.json"

st.title("Smart Glasses AI Translator")
st.write("Two-way Finnish <-> English voice & text translator for smart glasses.")

page = st.sidebar.radio(
    "Select Page:",
    ["Live Translator", "History & Statistics"]
)

history = load_history(HISTORY_FILE)

# PAGE 1: Live Translator
if page == "Live Translator":
    st.header("Live Translator")

    direction = st.selectbox(
        "Translation Direction:",
        ["Finnish -> English", "English -> Finnish"]
    )

    # Voice input option
    audio_value = st.audio_input("Record your voice (optional):")
    spoken_text = ""
    if audio_value is not None:
        spoken_text = speech_to_text(audio_value.getvalue(), direction)
        if spoken_text != "":
            st.info(f"Recognized Speech: {spoken_text}")
        else:
            st.warning("Could not recognize speech. Please try again or type below.")

    with st.form("translator_form"):
        user_text = st.text_area("Or enter/edit text to translate:", value=spoken_text)
        submitted = st.form_submit_button("Translate")

    if submitted:
        if user_text.strip() == "":
            st.warning("Please enter or record some text first.")
        else:
            translated_text = translate_text(user_text, direction)

            st.subheader("Smart Glasses Display:")
            st.success(translated_text)

            # Play audio translation
            audio_bytes = text_to_speech(translated_text, direction)
            if audio_bytes is not None:
                st.audio(audio_bytes, autoplay=True)

            new_record = {
                "direction": direction,
                "original": user_text.strip(),
                "translated": translated_text
            }
            history.append(new_record)
            save_history(HISTORY_FILE, history)

# PAGE 2: History & Statistics
elif page == "History & Statistics":
    st.header("Translation Statistics & History")

    if len(history) == 0:
        st.info("No translations recorded yet. Go to Live Translator to start!")
    else:
        st.subheader("Translations by Direction")
        stats = count_translations(history)
        st.bar_chart(stats)

        if st.button("Clear History"):
            save_history(HISTORY_FILE, [])
            st.rerun()

        st.subheader("Saved Conversations")
        for record in reversed(history):
            st.write(f"**[{record['direction']}]** {record['original']}  -->  *{record['translated']}*")