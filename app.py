import streamlit as st
import speech_recognition as sr

# Set up the Streamlit page configuration
st.set_page_config(page_title="Speech to Text Converter", page_icon="🎤", layout="centered")

def speech_to_text():
    # Initialize the recognizer class
    recognizer = sr.Recognizer()
    
    # Access the system microphone as the audio source
    with sr.Microphone() as source:
        # Use Streamlit status container to show live progress updates
        with st.status("Listening...", expanded=True) as status:
            status.update(label="Adjusting for background noise... Please wait.", state="running")
            # Calibrate the energy threshold for ambient noise
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            status.update(label="Ready! Please speak into your microphone now...", state="running")
            try:
                # Capture the audio data from the microphone
                audio_data = recognizer.listen(source, timeout=5, phrase_time_limit=10)
                status.update(label="Processing your voice...", state="running")
                
                # Convert speech to text using Google Web Speech API
                text = recognizer.recognize_google(audio_data)
                status.update(label="Transcription complete!", state="complete")
                return text
                
            except sr.WaitTimeoutError:
                status.update(label="Error: No speech detected. The program timed out.", state="error")
                return "❌ Error: No speech detected. The program timed out."
            except sr.UnknownValueError:
                status.update(label="Error: Could not understand the audio.", state="error")
                return "❌ Error: Could not understand the audio. Speak more clearly."
            except sr.RequestError as e:
                status.update(label=f"Error: API service issue; {e}", state="error")
                return f"❌ Error: Could not request results from the service; {e}"

# UI Layout
st.title("🎙️ Speech to Text Converter")
st.write("Click the microphone button below and start speaking.")

# Visual separator
st.divider()

# Centering the microphone button using Streamlit columns
col1, col2, col3 = st.columns([2, 1, 2])

with col2:
    # Big styled microphone button
    mic_clicked = st.button("🎤\n\nClick to Speak", use_container_width=True)

# Trigger the speech recognition logic on click
if mic_clicked:
    transcribed_text = speech_to_text()
    
    # Display the final output outside the status box
    if transcribed_text and not transcribed_text.startswith("❌"):
        st.success("📝 Transcribed Text:")
        st.info(transcribed_text)
    elif transcribed_text:
        st.error(transcribed_text)