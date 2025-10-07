import sounddevice as sd
import numpy as np

def record_audio(duration=5, fs=44100):
    """
    Records audio from microphone for given duration in seconds.
    Returns numpy array.
    """
    print(f"Recording for {duration} seconds...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    return recording, fs
