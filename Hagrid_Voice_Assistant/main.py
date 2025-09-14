import pyttsx3
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import time
import datetime
import pyjokes
import requests
import pyautogui
from PyDictionary import PyDictionary


# init pyttsx
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")

engine.setProperty('voice', voices[0].id)  # 1 for female and 0 for male voice


def speak(audio):
    engine.say(audio)
    engine.runAndWait()
    engine.stop()   # ensures speech finishes before moving on


def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("User said:" + query + "\n")
    except Exception as e:
        print(e)
        speak("I didn’t understand")
        return "None"
    return query


if __name__ == '__main__':

    speak("Hagrid assistance activated. How can I help you?")

    while True:
        query = take_command().lower()
        dictionary = PyDictionary()
        if 'wikipedia' in query:
            speak("Searching Wikipedia ...")
            query = query.replace("wikipedia", '')
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(results)
        elif 'who are you' in query:
            speak("I am Hagrid, developed by Ayush")
        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")
        elif 'date' in query:
            today = datetime.date.today().strftime("%B %d, %Y")
            speak(f"Today's date is {today}")
        elif 'joke' in query:
            joke = pyjokes.get_joke()
            speak(joke)
        elif 'screenshot' in query:
            speak("Taking screenshot")
            screenshot = pyautogui.screenshot()
            screenshot.save("screenshot.png")
            speak("Screenshot saved as screenshot.png")
        elif 'meaning of' in query:
            word = query.replace("meaning of", "").strip()
            meaning = dictionary.meaning(word)
            if meaning:
                speak(f"The meaning of {word} is {meaning}")
            else:
                speak("Sorry, I could not find the meaning")
        elif 'open notepad' in query:
            speak("Opening Notepad")
            os.system("notepad")
        elif 'open calculator' in query:
            speak("Opening Calculator")
            os.system("calc")
        elif 'open command prompt' in query or 'open cmd' in query:
            speak("Opening Command Prompt")
            os.system("start cmd")
        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("youtube.com")
        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("google.com")
        elif 'open github' in query:
            speak("Opening GitHub")
            webbrowser.open("github.com")
        elif 'open stackoverflow' in query:
            speak("Opening StackOverflow")
            webbrowser.open("stackoverflow.com")
        elif 'open spotify' in query:
            speak("Opening Spotify")
            webbrowser.open("spotify.com")
        elif 'open whatsapp' in query:
            speak("Opening WhatsApp Web")
            webbrowser.open("https://web.whatsapp.com")
        elif 'play music' in query:
            speak("Opening music")
            webbrowser.open("spotify.com")
        elif 'local disk d' in query:
            speak("Opening Local Disk D")
            webbrowser.open("D://")
        elif 'local disk c' in query:
            speak("Opening Local Disk C")
            webbrowser.open("C://")
        elif 'local disk e' in query:
            speak("Opening Local Disk E")
            webbrowser.open("E://")
        elif 'shutdown' in query:
            speak("Shutting down the system")
            os.system("shutdown /s /t 5")
        elif 'restart' in query:
            speak("Restarting the system")
            os.system("shutdown /r /t 5")
        elif 'lock system' in query:
            speak("Locking the system")
            os.system("rundll32.exe user32.dll, LockWorkStation")
        elif 'sleep' in query:
            speak("Goodbye from Hagrid")
            exit(0)
