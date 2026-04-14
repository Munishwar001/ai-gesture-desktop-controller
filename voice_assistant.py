import speech_recognition as sr
import pyttsx3
import threading
import time
from datetime import datetime
from config import *


class VoiceAssistant:
    def __init__(self, system_controller):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.system_controller = system_controller
        
        # Initialize TTS engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', VOICE_RATE)
        self.engine.setProperty('volume', VOICE_VOLUME)
        
        # Set voice to a deeper male voice if available
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if 'male' in voice.name.lower() or 'david' in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                break
        
        self.listening = False
        self.last_command = ""
        self.last_response = ""
        
        # Adjust for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
    
    def speak(self, text):
        """Convert text to speech"""
        self.last_response = text
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen_for_wake_word(self):
        """Listen for wake word in background"""
        try:
            with self.microphone as source:
                audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                text = self.recognizer.recognize_google(audio).lower()
                
                if WAKE_WORD in text:
                    return True
        except (sr.WaitTimeoutError, sr.UnknownValueError, sr.RequestError):
            pass
        
        return False
    
    def listen_for_command(self):
        """Listen for voice command after wake word"""
        try:
            with self.microphone as source:
                self.speak("Yes sir?")
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                command = self.recognizer.recognize_google(audio).lower()
                self.last_command = command
                return command
        except sr.WaitTimeoutError:
            self.speak("I didn't hear anything sir")
        except sr.UnknownValueError:
            self.speak("I didn't understand that sir")
        except sr.RequestError:
            self.speak("Speech recognition service unavailable")
        
        return None
    
    def process_command(self, command):
        """Process voice command and execute action"""
        if not command:
            return
        
        # Open applications
        if 'open chrome' in command or 'launch chrome' in command:
            self.speak("Opening Chrome")
            self.system_controller.open_app('chrome')
        
        elif 'open notepad' in command:
            self.speak("Opening Notepad")
            self.system_controller.open_app('notepad')
        
        elif 'open calculator' in command:
            self.speak("Opening Calculator")
            self.system_controller.open_app('calculator')
        
        # Volume control
        elif 'volume up' in command or 'increase volume' in command:
            self.speak("Increasing volume")
            self.system_controller.volume_up()
        
        elif 'volume down' in command or 'decrease volume' in command:
            self.speak("Decreasing volume")
            self.system_controller.volume_down()
        
        # Window control
        elif 'close window' in command:
            self.speak("Closing window")
            self.system_controller.close_window()
        
        elif 'minimize' in command:
            self.speak("Minimizing window")
            self.system_controller.minimize_window()
        
        elif 'maximize' in command:
            self.speak("Maximizing window")
            self.system_controller.maximize_window()
        
        # Time query
        elif 'time' in command:
            current_time = datetime.now().strftime("%I:%M %p")
            self.speak(f"It's {current_time}")
        
        # Date query
        elif 'date' in command:
            current_date = datetime.now().strftime("%B %d, %Y")
            self.speak(f"Today is {current_date}")
        
        else:
            self.speak("Command not recognized sir")
    
    def start_listening_thread(self):
        """Start background thread for wake word detection"""
        def listen_loop():
            while self.listening:
                if self.listen_for_wake_word():
                    command = self.listen_for_command()
                    if command:
                        self.process_command(command)
                time.sleep(0.1)
        
        self.listening = True
        thread = threading.Thread(target=listen_loop, daemon=True)
        thread.start()
    
    def stop_listening(self):
        """Stop listening for wake word"""
        self.listening = False
