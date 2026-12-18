
import speech_recognition as sr

# Initialize recognizer
recognizer = sr.Recognizer()

# Capture audio from microphone
with sr.Microphone() as source:

    print("Speak something...")
    recognizer.adjust_for_ambient_noise(source)

    audio = recognizer.listen(source)

    try:
        # Convert speech into text
        text = recognizer.recognize_google(audio)

        print("Recognized Text:", text)

    except sr.UnknownValueError:
        print("Sorry, could not understand the audio.")

    except sr.RequestError:
        print("Speech recognition service is unavailable.")
