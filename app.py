import streamlit as st
import tempfile
import os
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
from pydub import AudioSegment
from transcriber import transcribe_file
from summarizer import generate_notes
from ai_helpers import generate_extra_content  # <- new import
import speech_recognition as sr

st.title("🎙️ Voice & Video Notes Generator")

tab1, tab2 = st.tabs(["🎤 Live Voice → Notes", "📂 Upload Audio/Video"])

# ------------------ LIVE VOICE ------------------
with tab1:
    st.header("Record Your Voice")
    duration = st.number_input("Recording duration (seconds)", min_value=3, max_value=60, value=10)
    if st.button("Start Recording"):
        try:
            st.info("Recording... Speak now!")
            fs = 44100
            recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
            sd.wait()

            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_wav:
                write(tmp_wav.name, fs, np.int16(recording * 32767))
                temp_path = tmp_wav.name

            r = sr.Recognizer()
            with sr.AudioFile(temp_path) as source:
                audio_data = r.record(source)
            transcript = r.recognize_google(audio_data)

            st.subheader("🗣️ Transcript")
            st.write(transcript)

            # Generate notes
            notes = generate_notes(transcript)
            st.subheader("📝 Notes")
            st.write(notes)

            # Generate summary, flashcards, quiz
            extras = generate_extra_content(transcript)
            st.subheader("📚 Summary, Flashcards & Quiz")
            st.write(extras)

        except Exception as e:
            st.error(f"❌ Could not record or transcribe: {e}")
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

# ------------------ AUDIO/VIDEO FILE ------------------
with tab2:
    st.header("Upload Audio or Video File")
    uploaded_file = st.file_uploader(
        "Choose an audio or video file",
        type=["wav", "mp3", "flac", "m4a", "mp4", "mov", "mkv", "webm"]
    )

    if uploaded_file:
        try:
            # Prepare temp WAV file for transcription
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_wav:
                temp_path = tmp_wav.name

            filename = uploaded_file.name.lower()
            file_ext = filename.split(".")[-1]

            # If video, extract audio
            if file_ext in ["mp4", "mov", "mkv", "webm"]:
                with tempfile.NamedTemporaryFile(delete=False, suffix=f".{file_ext}") as tmp_video:
                    tmp_video.write(uploaded_file.read())
                    tmp_video.flush()

                # Extract audio using pydub + ffmpeg
                audio = AudioSegment.from_file(tmp_video.name)
                audio.export(temp_path, format="wav")
                os.remove(tmp_video.name)

            else:
                # Regular audio file
                audio = AudioSegment.from_file(uploaded_file)
                audio.export(temp_path, format="wav")

            # Transcribe
            transcript = transcribe_file(temp_path)
            st.subheader("🗣️ Transcript")
            st.write(transcript)

            # Generate notes
            notes = generate_notes(transcript)
            st.subheader("📝 Notes")
            st.write(notes)

            # Generate summary, flashcards, quiz
            extras = generate_extra_content(transcript)
            st.subheader("📚 Summary, Flashcards & Quiz")
            st.write(extras)

        except Exception as e:
            st.error(f"❌ Error processing file: {e}")
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)
