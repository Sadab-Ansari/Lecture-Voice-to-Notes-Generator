import speech_recognition as sr
import tempfile
import scipy.io.wavfile as wav
import numpy as np

def transcribe_audio(audio: np.ndarray, fs: int):
    """
    Convert numpy audio array to text using Google SpeechRecognition.
    """
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_wav:
        wav.write(temp_wav.name, fs, audio)
        temp_path = temp_wav.name

    recognizer = sr.Recognizer()
    with sr.AudioFile(temp_path) as source:
        audio_data = recognizer.record(source)
        try:
            text = recognizer.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            return "[Could not understand audio]"
        except sr.RequestError:
            return "[Speech service error]"

def transcribe_file(file_path: str):
    """
    Transcribe uploaded audio file (wav, mp3, etc.)
    """
    recognizer = sr.Recognizer()
    with sr.AudioFile(file_path) as source:
        audio_data = recognizer.record(source)
        try:
            text = recognizer.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            return "[Could not understand audio]"
        except sr.RequestError:
            return "[Speech service error]"
