import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes

import pyttsx3
engine = pyttsx3.init()
engine.say("hey! say tell me joke")
engine.runAndWait()

import speech_recognition as sr

r = sr.Recognizer()
with sr.Microphone() as source:
    print("Speak something...")
    audio = r.listen(source)

print("You said:", r.recognize_google(audio))

import pyjokes
print(pyjokes.get_joke())

