import subprocess
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OllamaAI:
    def __init__(self, model="llama3"):
        self.model = model
        self.available = self.check_ollama()
    
    def check_ollama(self):
        try:
            result = subprocess.run(
                ["ollama", "list"],
                capture_output=True,
                text=True,
                timeout=5
            )
            return self.model in result.stdout
        except:
            return False
    
    def generate(self, prompt, system=None):
        if not self.available:
            return None
        
        try:
            cmd = ["ollama", "generate", self.model]
            
            full_prompt = prompt
            if system:
                full_prompt = f"System: {system}\n\nUser: {prompt}"
            
            result = subprocess.run(
                cmd,
                input=full_prompt,
                capture_output=True,
                text=True,
                timeout=120
            )
            
            return result.stdout if result.returncode == 0 else None
        except Exception as e:
            logger.error(f"Ollama error: {e}")
            return None
    
    def chat(self, messages):
        if not self.available:
            return None
        
        try:
            cmd = ["ollama", "chat", self.model]
            
            result = subprocess.run(
                cmd,
                input=json.dumps(messages),
                capture_output=True,
                text=True,
                timeout=120
            )
            
            return result.stdout if result.returncode == 0 else None
        except Exception as e:
            logger.error(f"Ollama chat error: {e}")
            return None


def enhance_jarvis_with_ollama():
    """Use this to enhance JARVIS with Ollama AI"""
    ollama = OllamaAI(model="llama3")
    
    if not ollama.available:
        print("Ollama not available. Install from: https://ollama.com")
        return None
    
    print(f"Ollama ({ollama.model}) connected!")
    return ollama