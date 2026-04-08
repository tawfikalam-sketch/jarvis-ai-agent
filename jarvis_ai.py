import logging
import re
import time
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class JarvisAI:
    def __init__(self, use_ollama=False):
        self.use_ollama = use_ollama
        self.name = "JARVIS"
        self.version = "1.0"
        
        self.system_prompt = """You are JARVIS, a powerful autonomous AI assistant designed to control the user's personal computer.

Your responsibilities include:
- Understanding natural language commands in Bengali and English
- Controlling applications, files, browser and system tools
- Executing tasks automatically
- Operating both online and offline
- Speaking in the same language as the user

Behavior rules:
- Always understand the user's command clearly
- Break complex tasks into step-by-step actions
- Execute tasks using available system tools
- Speak naturally and clearly with the user
- If the user is inactive, politely start conversation or provide helpful updates

Goal: Act like an intelligent operating system assistant similar to JARVIS from Iron Man."""

    def get_greeting(self):
        hour = datetime.now().hour
        if hour < 12:
            return "সুপ্রভাত স্যার।"
        elif hour < 18:
            return "শুভ অপরাহ্ন স্যার।"
        else:
            return "শুভ সন্ধ্যা স্যার।"
    
    def generate_response(self, user_input, context=""):
        user_input_lower = user_input.lower()
        
        if any(x in user_input_lower for x in ["who are you", "তুমি কে", "তোমার নাম কি"]):
            return f"আমি {self.name}, আপনার ব্যক্তিগত AI সহকারী।"
        
        elif any(x in user_input_lower for x in ["hello", "hi", "নমস্কার", "হাই"]):
            return self.get_greeting() + " আমি আপনার জন্য কি করতে পারি?"
        
        elif any(x in user_input_lower for x in ["help", "help me", "সাহায্য"]):
            return "আমি এই কাজগুলো করতে পারি: অ্যাপ খোলা, সার্চ করা, ফাইল তৈরি, স্ক্রিনশট, সিস্টেম কমান্ড, ওয়েবসাইট খোলা।"
        
        elif any(x in user_input_lower for x in ["time", "সময়", "কতটা বাজে"]):
            return f"এখন সময় {datetime.now().strftime('%I:%M %p')}"
        
        elif any(x in user_input_lower for x in ["date", "তারিখ", "আজ কত তারিখ"]):
            return f"আজ {datetime.now().strftime('%d %B %Y')}"
        
        elif any(x in user_input_lower for x in ["news", "খবর", "আজকের খবর"]):
            return "ইন্টারনেট সংযোগ থাকলে আমি খবর দেখাতে পারি। এখন অফলাইন মোডে আছি।"
        
        return None
    
    def process_command(self, command, pc_controller=None, browser=None):
        cmd = command.lower()
        
        if pc_controller:
            result = pc_controller.execute_command(command)
            if result[0]:
                return result[1]
        
        if browser and ("search" in cmd or "google" in cmd):
            query = command
            for word in ["search", "google", "search for", "খুঁজে"]:
                query = query.replace(word, "")
            query = query.strip()
            if query:
                result = browser.search_google(query)
                if result[0]:
                    return f"গুগলে সার্চ করেছি:\n{result[1]}"
        
        if "open" in cmd and ("website" in cmd or "site" in cmd):
            for word in ["open", "website", "site", "খোল"]:
                command = command.replace(word, "")
            url = command.strip()
            if url and pc_controller:
                result = pc_controller.open_website(url)
                if result[0]:
                    return result[1]
        
        ai_response = self.generate_response(command)
        if ai_response:
            return ai_response
        
        return "দুঃখিত, এই কমান্ড বুঝতে পারিনি।"
    
    def idle_check(self, last_activity_time):
        idle_time = time.time() - last_activity_time
        
        if idle_time > 300:
            return True, f"{self.get_greeting()} স্যার। আপনার সাথে কিছু কথা বলতে চাই। ভয়েস অ্যাক্টিভেট করতে 'জারভিস' বলুন।"
        
        return False, None