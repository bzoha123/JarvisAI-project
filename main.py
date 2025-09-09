import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLib
import requests
from gtts import gTTS
import pygame
import os
import google.generativeai as genai

recognizer = sr.Recognizer()
newsapi = "5a97f6cb27b746a38bd63d52c01e6161"

# ---------- SPEAK FUNCTION USING gTTS ----------
def speak(text):
    print(f"Jarvis: {text}")
    tts = gTTS(text)
    tts.save('temp.mp3')

    pygame.mixer.init()
    pygame.mixer.music.load('temp.mp3')
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")

# ---------- AI PROCESS WITH GEMINI ----------
def aiProcess(command):
    genai.configure(api_key="AIzaSyCLQiU5u_rXkYr0ZjYqPT6h523G-eqpWtw")
    model = genai.GenerativeModel("gemini-1.5-flash")
    system_message = "You are a virtual assistant named Jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses."
    prompt = f"{system_message}\nUser: {command}"
    response = model.generate_content(prompt)
    return response.text

# ---------- COMMAND HANDLER ----------
def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLib.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code == 200:
            articles = r.json().get('articles', [])
            for article in articles[:5]:
                speak(article['title'])
    else:
        output = aiProcess(c)
        speak(output)

# ---------- MAIN ----------
if __name__ == "__main__":
    speak("Initializing Jarvis...")
    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=1)

            word = recognizer.recognize_google(audio).lower()

            if word == "jarvis":
                speak("Yes")
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    print("Jarvis Active...")
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                    processCommand(command)

        except Exception as e:
            print("Error:", e)
