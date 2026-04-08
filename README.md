# JARVIS AI Agent - Setup Guide

## Requirements

### 1. Install Python
Download from: https://www.python.org/downloads/

### 2. Install Required Packages
```bash
pip install -r requirements.txt
```

For voice features, you may also need:
```bash
pip install pipwin
pipwin install pyaudio
```

### 3. Download ChromeDriver
- Download ChromeDriver from: https://chromedriver.chromium.org/
- Place chromedriver.exe in the project folder or add to PATH

### 4. (Optional) Install Ollama for Offline AI
- Download from: https://ollama.com
- Run: `ollama run llama3`

## Usage

### Text Mode
```bash
python main.py
```

### Voice Mode
```bash
python main.py voice
```

## Features

| Feature | Command Example |
|---------|-----------------|
| Open App | "open notepad", "open chrome" |
| Close App | "close notepad" |
| Search Google | "search python tutorial" |
| Open Website | "open website facebook.com" |
| Screenshot | "take screenshot" |
| System Info | "system info" |
| Shutdown | "shutdown pc" |
| Restart | "restart pc" |
| Lock | "lock pc" |
| Time/Date | "what time is it", "what's the date" |

## Project Structure

```
├── main.py              # Main launcher
├── jarvis_ai.py         # AI Brain
├── voice_system.py      # Voice input/output
├── pc_control.py        # PC control module
├── browser_automation.py # Browser automation
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Troubleshooting

### Voice not working?
- Check microphone is connected
- Run: `pipwin install pyaudio`

### Browser automation not working?
- Download matching ChromeDriver version
- Place in project folder

### Ollama not connecting?
- Run Ollama first: `ollama serve`
- Then: `ollama run llama3`