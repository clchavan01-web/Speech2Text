# Speech to Text Converter

A simple Streamlit app that converts spoken words into text using the microphone and the SpeechRecognition library.

## Features
- Record audio from the microphone
- Transcribe speech using Google Web Speech API
- Display the transcription in the browser

## Run locally
1. Create a virtual environment
2. Install dependencies
3. Start the app

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Notes
- This app requires a working microphone.
- Internet access is required for the speech recognition service.
