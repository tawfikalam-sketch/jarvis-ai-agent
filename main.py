import sys
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    from jarvis_ai import JarvisAI
    from voice_system import VoiceSystem
    from pc_control import PCController
    from browser_automation import BrowserAutomation
    MODULES_AVAILABLE = True
except ImportError as e:
    logger.warning(f"Some modules not available: {e}")
    MODULES_AVAILABLE = False

class JarvisLauncher:
    def __init__(self):
        self.jai = JarvisAI(use_ollama=False)
        self.pc = None
        self.browser = None
        self.voice = None
        self.running = False
        self.last_activity = time.time()
    
    def initialize(self):
        print("=" * 50)
        print("  JARVIS AI Assistant v1.0")
        print("  Initializing...")
        print("=" * 50)
        
        if MODULES_AVAILABLE:
            try:
                self.pc = PCController()
                print("[✓] PC Controller Ready")
            except Exception as e:
                print(f"[!] PC Controller: {e}")
            
            try:
                self.browser = BrowserAutomation(headless=False)
                print("[✓] Browser Automation Ready")
            except Exception as e:
                print(f"[!] Browser: {e}")
            
            try:
                self.voice = VoiceSystem()
                print("[✓] Voice System Ready")
            except Exception as e:
                print(f"[!] Voice System: {e}")
        else:
            print("[!] Running in demo mode (install dependencies)")
        
        print("=" * 50)
        print("JARVIS Ready!")
        print("=" * 50)
    
    def text_mode(self):
        print("\n--- Text Mode ---")
        print("Type 'exit' to quit\n")
        
        while self.running:
            try:
                user_input = input("You: ")
                self.last_activity = time.time()
                
                if user_input.lower() in ["exit", "বের হও", "বের হ"]:
                    self.speak("আবার দেখা হবে স্যার।")
                    break
                
                response = self.jai.process_command(user_input, self.pc, self.browser)
                print(f"JARVIS: {response}")
                self.speak(response)
                
            except KeyboardInterrupt:
                break
    
    def voice_mode(self):
        print("\n--- Voice Mode ---")
        print("Say 'JARVIS' to activate, 'exit' to quit\n")
        
        self.speak("ভয়েস মোড চালু হয়েছে স্যার।")
        
        while self.running:
            try:
                command = self.voice.listen(timeout=5)
                self.last_activity = time.time()
                
                if command and "exit" in command.lower():
                    self.speak("আবার দেখা হবে স্যার।")
                    break
                
                if command:
                    response = self.jai.process_command(command, self.pc, self.browser)
                    self.speak(response)
                
                idle_check, msg = self.jai.idle_check(self.last_activity)
                if idle_check:
                    self.speak(msg)
                
            except KeyboardInterrupt:
                break
    
    def speak(self, text):
        if self.voice:
            try:
                self.voice.speak(text)
            except:
                print(f"JARVIS: {text}")
    
    def run(self, mode="text"):
        self.running = True
        self.initialize()
        
        if mode == "voice" and self.voice:
            self.voice_mode()
        else:
            self.text_mode()
        
        if self.browser:
            self.browser.close()
        
        print("\nJARVIS Shutdown Complete.")

def main():
    mode = "text"
    if len(sys.argv) > 1:
        if sys.argv[1] in ["voice", "v"]:
            mode = "voice"
        elif sys.argv[1] in ["help", "h"]:
            print("Usage: python main.py [mode]")
            print("Modes: text (default), voice")
            return
    
    jarvis = JarvisLauncher()
    jarvis.run(mode)

if __name__ == "__main__":
    main()