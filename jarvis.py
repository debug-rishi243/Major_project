import sys
import webbrowser
import datetime
import wikipedia
try:
    import speech_recognition as sr
except Exception:
    sr = None
try:
    import pyttsx3
except Exception:
    pyttsx3 = None

import musicLibrary


class Jarvis:
    def __init__(self, voice=True):
        self.voice = voice
        self.engine = None
        if pyttsx3 and voice:
            try:
                self.engine = pyttsx3.init()
            except Exception:
                self.engine = None
        self.recognizer = sr.Recognizer() if sr else None

    def speak(self, text: str):
        # Always print so text-mode works nicely
        print("Jarvis:", text)
        if self.engine:
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception:
                # TTS failed — ignore and continue
                pass

    def listen(self, prompt: str = "Listening (or type): ") -> str:
        # Try voice input if available; otherwise fallback to text input
        if self.recognizer:
            try:
                with sr.Microphone() as source:
                    self.speak(prompt)
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=8)
                    return self.recognizer.recognize_google(audio)
            except Exception as e:
                print("Voice input not available (fallback to text):", e)

        try:
            return input("You: ")
        except Exception:
            return ""

    def handle(self, command: str):
        c = command.lower().strip()
        if not c:
            return
        if c in ("exit", "quit", "bye", "goodbye"):
            self.speak("Goodbye.")
            sys.exit(0)

        if "time" in c:
            now = datetime.datetime.now().strftime("%I:%M %p")
            self.speak(f"The time is {now}")
            return

        if "open youtube" in c:
            webbrowser.open("https://youtube.com")
            self.speak("Opening YouTube")
            return

        if "open google" in c:
            webbrowser.open("https://google.com")
            self.speak("Opening Google")
            return

        if c.startswith("search wikipedia") or c.startswith("wikipedia"):
            # allow: 'search wikipedia bitcoin' or 'wikipedia bitcoin'
            topic = command.replace("search wikipedia", "", 1).replace("wikipedia", "", 1).strip()
            if not topic:
                self.speak("What should I search for on Wikipedia?")
                topic = self.listen()
            try:
                summary = wikipedia.summary(topic, sentences=2)
                self.speak(summary)
            except Exception as e:
                self.speak(f"Sorry, I couldn't find that: {e}")
            return

        if c.startswith("play"):
            # Expect 'play <song_key>' where song_key matches keys in musicLibrary.music
            parts = c.split()
            if len(parts) >= 2:
                key = parts[1]
                link = musicLibrary.music.get(key)
                if link:
                    self.speak(f"Playing {key}")
                    webbrowser.open(link)
                else:
                    keys = ", ".join(musicLibrary.music.keys())
                    self.speak("I don't have that song. Available: " + keys)
            else:
                keys = ", ".join(musicLibrary.music.keys())
                self.speak("Which song? Available: " + keys)
            return

        # Unknown command — short help
        self.speak("I don't know that command. Try: 'time', 'play <song>', 'search wikipedia <topic>', 'open youtube', or 'exit'.")


def main():
    jarvis = Jarvis(voice=True)
    jarvis.speak("Initializing Jarvis. Say 'Jarvis' or type a command.")

    while True:
        cmd = jarvis.listen("Say a command or type it now:")
        if cmd.strip().lower() == "jarvis":
            jarvis.speak("Yes?")
            cmd = jarvis.listen()
        jarvis.handle(cmd)


if __name__ == "__main__":
    main()
