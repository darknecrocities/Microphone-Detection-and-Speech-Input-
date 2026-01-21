import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import pyttsx3

# Step 1: Detect microphones
print("Available microphones:")
devices = sd.query_devices()
for i, device in enumerate(devices):
    print(f"{i}: {device['name']}")

# Step 2: Record audio
fs = 44100
duration = 5

print("\nRecording... Speak now.")
recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
sd.wait()
wav.write("recorded_audio.wav", fs, recording)
print("Recording saved as recorded_audio.wav")

# Step 3: Try Speech to Text (offline)
recognizer = sr.Recognizer()
with sr.AudioFile("recorded_audio.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_sphinx(audio)
    print("Recognized Text:", text)
except:
    print("Speech recognition failed. Please type your text instead.")
    text = input("Enter text: ")

# Step 4: Text to Speech (SLOWER)
engine = pyttsx3.init()
rate = engine.getProperty('rate')
engine.setProperty('rate', rate - 70)  # Slow down speech
engine.say(text)
engine.runAndWait()

# Arron Kian Parejas - CS-301