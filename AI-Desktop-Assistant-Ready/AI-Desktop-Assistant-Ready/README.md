# AI Desktop Assistant

A lightweight Python desktop assistant that combines **speech recognition**, **text-to-speech**, **command-based actions**, a **Tkinter GUI**, and **live weather lookup**.

## Features

- 🎙️ Convert microphone speech to text using Google Speech Recognition
- 🔊 Respond using offline text-to-speech with `pyttsx3`
- 🖥️ Simple Tkinter desktop interface
- 🌐 Open Google and YouTube from voice/text commands
- 🎵 Play a predefined YouTube track
- 🕒 Report the current time
- 🌤️ Fetch current weather for Haridwar
- 🧹 Clear the assistant conversation window

## Tech Stack

Python 3 • Tkinter • SpeechRecognition • PyAudio • pyttsx3 • Requests • BeautifulSoup

## Project Structure

```text
AI-Desktop-Assistant/
├── main.py                # Tkinter application entry point
├── action.py              # Command routing and assistant actions
├── speech_to_text.py      # Microphone input and speech recognition
├── text_to_speech.py      # Voice responses
├── weather.py             # Weather lookup
├── requirements.txt       # Python dependencies
├── .gitignore             # Git exclusions
├── .env.example           # Environment placeholder
└── README.md              # Documentation
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd AI-Desktop-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> `PyAudio` may require an OS-specific installation method depending on your Python version and operating system.

### 4. Run the assistant

```bash
python main.py
```

## Example Commands

```text
what is your name
hello
good morning
what time is it
open google
open youtube
play music
what's the weather
shutdown
```

## How It Works

```text
User input
   │
   ├── Text input ───────┐
   │                     │
   └── Microphone ──> Speech-to-Text
                         │
                         ▼
                  Command Dispatcher
                    (action.py)
                         │
          ┌──────────────┼──────────────┐
          ▼              ▼              ▼
     Web Browser      Weather       Time/Responses
          │              │              │
          └──────────────┼──────────────┘
                         ▼
                    Text-to-Speech
                         │
                         ▼
                    GUI Response
```

## Notes

- Speech recognition uses Google's recognition service and therefore needs an internet connection.
- Weather data is retrieved from Google's weather search results.
- The weather parser currently defaults to **Haridwar**. Pass another city to `weather.weather("City")` to change it.
- No API keys are required by the current implementation.

## Future Improvements

- Add a configurable location field for weather
- Replace keyword matching with an intent classifier or LLM
- Add application launching and system controls
- Add wake-word detection for hands-free use
- Add conversation history and persistent settings
- Package the assistant as a Windows executable

## Portfolio Note

This project demonstrates how multiple Python components can be integrated into a small desktop AI-style assistant: GUI development, speech interfaces, web automation, API/web parsing, and modular command handling.
