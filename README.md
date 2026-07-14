# Jarvis — Simple Assistant

This repository contains a small, local Jarvis-like assistant implemented in Python.

Features
- Text and optional voice input (requires microphone + PyAudio)
- Text-to-speech via `pyttsx3` (offline)
- Basic commands: tell the time, open websites, search Wikipedia, play songs from `musicLibrary.py`

Quick start (recommended)

1. Create and activate a Python virtual environment (Windows PowerShell):

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. (Optional) If you want microphone support on Windows, install PyAudio via pipwin:

```powershell
pip install pipwin
pipwin install pyaudio
```

3. Run Jarvis (text-mode fallback available):

```powershell
py jarvis.py
```

Usage notes
- Say or type `jarvis` to trigger an interactive voice prompt when voice is enabled.
- `musicLibrary.py` contains a small mapping of song keys to YouTube links. Use `play <key>` to open the link in your browser.
- If voice input fails, the program will ask you to type commands.

Next steps you might want to add
- Integrate OpenAI or other conversational backend (the repo already has starter code in `main.py` / `client.py`).
- Add local file music playback instead of opening YouTube links.
- Add scheduling, notifications, and system integration.

If you'd like, I can:
- wire `main.py` to call `jarvis.py`,
- expand the command set,
- or add a Windows installer / shortcut to start Jarvis on login.
