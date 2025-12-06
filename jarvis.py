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