import speech_recognition as sr

# Create recognizer object
recognizer = sr.Recognizer()

# Load audio file
with sr.AudioFile("input.wav") as source:
    audio = recognizer.record(source)

# Recognize speech using Google API
try:
    text = recognizer.recognize_google(audio)
    print("Recognized Text:")
    print(text)
except sr.UnknownValueError:
    print("Could not understand audio")
except sr.RequestError:
    print("API unavailable")
