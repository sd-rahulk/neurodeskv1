import webbrowser
from datetime import datetime
from rapidfuzz import fuzz


class CommandEngine:
    def __init__(self, ui):
        self.ui = ui  # access to orb + UI

    def execute(self, command):
        command = command.lower()

        # === ORB STATES ===
        if "listen" in command:
            self.ui.orb.set_state("listening")
            return

        if "think" in command:
            self.ui.orb.set_state("thinking")
            return

        if "speak" in command:
            self.ui.orb.set_state("speaking")
            return

        if "idle" in command:
            self.ui.orb.set_state("idle")
            return

        # === TIME ===
        if "time" in command:
            now = datetime.now().strftime("%H:%M:%S")
            self.ui.voice.speak(f"The time is {now}")
            return

    def match(self, text, keywords):
        return any(fuzz.partial_ratio(text, k) > 70 for k in keywords)

    def execute(self, command):
        command = command.lower()

        print("Raw:", command)

        # === OPEN GOOGLE ===
        if self.match(command, ["open google", "google", "go to google"]):
            self.ui.voice.speak("Opening Google")
            webbrowser.open("https://google.com")
            return

        # === OPEN YOUTUBE ===
        if self.match(command, ["open youtube", "youtube"]):
            webbrowser.open("https://youtube.com")
            return

        # === TIME ===
        if self.match(command, ["time", "what time"]):
            now = datetime.now().strftime("%H:%M:%S")
            print("Time:", now)
            return

        print("Unknown command:", command)