import speech_recognition as sr

def recognize_audio(filename):
    recognizer = sr.Recognizer()

    with sr.AudioFile(filename) as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"\nFile: {filename}")
        print("Recognized Text:", text)
    except sr.UnknownValueError:
        print(f"\nFile: {filename}")
        print("Could not understand audio")
    except sr.RequestError:
        print("Internet connection required")

# Test original file
recognize_audio("input.wav")

# Test noisy files

recognize_audio("noisy_10dB.wav")

