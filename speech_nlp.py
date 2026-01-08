import speech_recognition as sr
from gtts import gTTS
import os
import playsound
import openai


# ----------- TEXT TO SPEECH ----------
def speak(text):
    tts = gTTS(text=text, lang='en')
    tts.save("reply.mp3")
    playsound.playsound("reply.mp3")
    os.remove("reply.mp3")


# ----------- SPEECH TO TEXT ----------
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Speak now...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("📝 You said:", text)
        return text
    except:
        print("❌ I couldn't understand.")
        return ""


# ----------- SIMPLE AI BRAIN ----------
def answer(query):
    # VERY SIMPLE RULE BASED ANSWERS
    query = query.lower()

    if "hello" in query:
        return "Hello ciph, how can I help you?"
    if "your name" in query:
        return "I am your mini voice assistant."
    if "time" in query:
        import datetime
        return f"The time is {datetime.datetime.now().strftime('%I:%M %p')}."
    if "bye" in query:
        return "Goodbye, have a great day!"
    
    # default
    return "I heard you, but I am still learning."


# ----------- MAIN LOOP ----------
print("🎯 Mini Speech ChatGPT Ready!")

while True:
    text = listen()
    if text:
        reply = answer(text)
        print("🤖:", reply)
        speak(reply)

    if "bye" in text.lower():
        break
