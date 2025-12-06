import speech_recognition as sr
import pyttsx3
import os
import pyautogui
import webbrowser
import time

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170)


def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()


def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio, language='en-US')
            return command.lower()
        except:
            return "None"
        
def run_jarvis():
    speak("System Online")
    while True:
        command = take_command()
        if 'none' in command: continue 

        if 'open notepad' in command:
            speak("Open Notepad")
            os.system("start notepad")

        elif 'open calculator' in command:
            speak("Open Calculator")
            os.system("start calc") 

        elif 'open google' in command:
            webbrowser.open("google.com")
        elif 'open youtube' in command:
            webbrowser.open("youtube.com")     


        elif 'close window' in command:
            speak("Closing window")
            pyautogui.hotkey('alt', 'f4')


        elif 'type this' in command:
            text = command.replace("type this", "").strip()
            pyautogui.write(text)