import speech_recognition as sr
import pyttsx3
import os
import pyautogui
import webbrowser
import time
import datetime
import pyjokes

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

def run_jarvis():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning Sir")
    elif 12 <= hour < 18:
        speak("Good Afternoon Sir")
    else:
        speak("Good Evening Sir")
        
    speak("Jarvis is online.")
    
    while True:
        command = take_command()
        
        if 'none' in command:
            continue

        # --- 1. Wikipedia Search (Browser Open) ---
        # වෙනස් කළ කොටස: දැන් විස්තර කියවන්නේ නෑ, කෙලින්ම Browser එකේ Open කරනවා
        if 'wikipedia' in command:
            speak("Opening Wikipedia page...")
            # 'wikipedia' වචනය අයින් කරලා ඉතුරු ටික ගන්නවා (උදා: elon musk)
            search_term = command.replace("wikipedia", "").strip()
            # Wikipedia Link එක හදනවා
            url = f"https://en.wikipedia.org/wiki/{search_term}"
            webbrowser.open(url)

        # --- 2. Basic Info ---
        elif 'time' in command:
            strTime = datetime.datetime.now().strftime("%H:%M")
            speak(f"Sir, the time is {strTime}")

        elif 'date' in command:
            today = datetime.date.today()
            speak(f"Today's date is {today}")

        elif 'joke' in command:
            joke = pyjokes.get_joke()
            speak(joke)

        # --- 3. Opening Apps ---
        elif 'open notepad' in command:
            speak("Open Notepad")
            os.system("start notepad")

        elif 'open calculator' in command:
            speak("Open Calculator")
            os.system("start calc")

        elif 'open google' in command:
            speak("Open Google")
            webbrowser.open("google.com")

        elif 'open youtube' in command:
            speak("Open YouTube")
            webbrowser.open("youtube.com")
            
        elif 'open facebook' in command:
            speak("Open Facebook")
            webbrowser.open("facebook.com")

        # --- 4. Closing Apps ---
        elif 'close notepad' in command or 'close window' in command:
            speak("Close Window")
            pyautogui.click() 
            pyautogui.hotkey('alt', 'f4')

        # --- 5. Typing & Screenshot ---
        elif 'type this' in command:
            text = command.replace("type this", "").strip()
            speak(f"Typing {text}")
            pyautogui.write(text)

        elif 'screenshot' in command:
            speak("Taking screenshot")
            name = str(time.time()) + ".png"
            pyautogui.screenshot(name)
            speak("Screenshot saved")

        # --- 6. Exit ---
        elif 'stop' in command or 'exit' in command or 'goodbye' in command:
            speak("Goodbye Sir.")
            break

if __name__ == "__main__":
    run_jarvis()