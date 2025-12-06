import speech_recognition as sr
import pyttsx3
import os
import pyautogui
import webbrowser
import time

# --- System Setup ---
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
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            print("Recognizing...")
            command = recognizer.recognize_google(audio, language='en-US')
            print(f"User said: {command}")
            return command.lower()
        except Exception as e:
            return "None"

# --- Main Logic ---
def run_jarvis():
    speak("System Online")
    
    while True:
        command = take_command()
        
        if 'none' in command:
            continue

        # --- A. Opening Apps (System Commands - 100% Working) ---
        if 'open notepad' in command:
            speak("Open Notepad")
            os.system("start notepad") # මෙය කෙලින්ම Notepad විවෘත කරයි

        elif 'open calculator' in command:
            speak("Open Calculator")
            os.system("start calc")    # මෙය Calculator විවෘත කරයි

        elif 'open google' in command:
            speak("Open Google")
            webbrowser.open("google.com")

        elif 'open youtube' in command:
            speak("Open YouTube")
            webbrowser.open("youtube.com")

        # --- B. Closing Apps ---
        elif 'close notepad' in command or 'close window' in command:
            speak("Close Window")
            # වහන්න කලින් පොඩි වෙලාවක් දෙනවා Active වෙන්න
            pyautogui.click() 
            pyautogui.hotkey('alt', 'f4')

        # --- C. Typing ---
        elif 'type this' in command:
            text = command.replace("type this", "").strip()
            speak(f"Typing {text}")
            pyautogui.write(text)

        # --- D. Exit ---
        elif 'stop' in command or 'exit' in command:
            speak("Goodbye")
            break

if __name__ == "__main__":
    run_jarvis()










