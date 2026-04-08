import os
import subprocess
import psutil
import pyautogui
import logging
import webbrowser
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PCController:
    def __init__(self):
        self.platform = os.name
    
    def open_app(self, app_name):
        app_mapping = {
            "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
            "notepad": "notepad",
            "calculator": "calc",
            "word": "winword",
            "excel": "excel",
            "vscode": "code",
            "terminal": "cmd",
            "explorer": "explorer",
            "settings": "ms-settings:"
        }
        
        app_path = app_mapping.get(app_name.lower())
        if app_path:
            try:
                if os.path.isfile(app_path):
                    os.startfile(app_path)
                else:
                    subprocess.Popen(app_path, shell=True)
                return True, f"{app_name} খুলে দিয়েছি।"
            except Exception as e:
                return False, f"এরর: {str(e)}"
        return False, f"{app_name} পাওয়া যায়নি।"
    
    def close_app(self, app_name):
        for proc in psutil.process_iter(['name']):
            try:
                if app_name.lower() in proc.info['name'].lower():
                    proc.terminate()
                    return True, f"{app_name} বন্ধ করে দিয়েছি।"
            except:
                pass
        return False, f"{app_name} পাওয়া যায়নি।"
    
    def system_command(self, command):
        cmd = command.lower()
        
        if "shutdown" in cmd:
            os.system("shutdown /s /t 60")
            return True, "পিসি ১ মিনিটের মধ্যে বন্ধ হবে।"
        
        elif "restart" in cmd:
            os.system("shutdown /r /t 30")
            return True, "পিসি রিস্টার্ট হবে।"
        
        elif "sleep" in cmd:
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
            return True, "পিসি স্লিপ মোডে যাচ্ছে।"
        
        elif "lock" in cmd:
            os.system("rundll32.exe user32.dll,LockWorkStation")
            return True, "পিসি লক করে দিয়েছি।"
        
        return False, "কমান্ড বুঝতে পারিনি।"
    
    def take_screenshot(self):
        screenshot = pyautogui.screenshot()
        filename = f"screenshot_{int(time.time())}.png"
        screenshot.save(filename)
        return True, f"স্ক্রিনশট সেভ হয়েছে: {filename}"
    
    def get_system_info(self):
        cpu = psutil.cpu_percent()
        memory = psutil.virtual_memory()
        battery = psutil.sensors_battery()
        
        info = f"CPU: {cpu}%, RAM: {memory.percent}%"
        if battery:
            info += f", Battery: {battery.percent}%"
        
        return True, info
    
    def create_file(self, filename, content=""):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            return True, f"{filename} তৈরি হয়েছে।"
        except Exception as e:
            return False, f"এরর: {str(e)}"
    
    def read_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            return True, content
        except Exception as e:
            return False, f"এরর: {str(e)}"
    
    def open_website(self, url):
        try:
            webbrowser.open(url)
            return True, f"{url} খুলে দিয়েছি।"
        except Exception as e:
            return False, f"এরর: {str(e)}"
    
    def execute_command(self, command):
        cmd = command.lower()
        
        if any(x in cmd for x in ["open", "start", "run"]):
            for app in ["chrome", "notepad", "calculator", "word", "excel", "vscode"]:
                if app in cmd:
                    return self.open_app(app)
        
        elif any(x in cmd for x in ["close", "stop"]):
            for app in ["chrome", "notepad", "word"]:
                if app in cmd:
                    return self.close_app(app)
        
        elif any(x in cmd for x in ["shutdown", "restart", "sleep", "lock"]):
            return self.system_command(cmd)
        
        elif "screenshot" in cmd:
            return self.take_screenshot()
        
        elif "system info" in cmd or "info" in cmd:
            return self.get_system_info()
        
        elif "search" in cmd and "google" in cmd:
            query = cmd.replace("search", "").replace("google", "").strip()
            return self.open_website(f"https://www.google.com/search?q={query}")
        
        return False, "কমান্ড বুঝতে পারিনি।"