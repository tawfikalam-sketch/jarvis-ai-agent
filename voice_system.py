import speech_recognition as sr
import pyttsx3
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VoiceSystem:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)
        self.tts_engine.setProperty('volume', 1.0)
        
    def speak(self, text):
        logger.info(f"JARVIS: {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def listen(self, timeout=5, phrase_time_limit=10):
        with sr.Microphone() as source:
            logger.info("Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                command = self.recognizer.recognize_google(audio, language='bn-BD')
                logger.info(f"User said: {command}")
                return command
            except sr.UnknownValueError:
                self.speak("দুঃখিত, আমি বুঝতে পারিনি। আবার বলুন।")
                return None
            except sr.RequestError:
                self.speak("ভয়েস সার্ভার সমস্যা হয়েছে।")
                return None
    
    def listen_continuous(self, callback):
        while True:
            command = self.listen()
            if command:
                callback(command)