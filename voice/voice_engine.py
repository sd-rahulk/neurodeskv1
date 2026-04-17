import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer
import pyttsx3


class VoiceEngine:
    def __init__(self, ui):
        self.ui = ui

        self.tts = pyttsx3.init()

# Optional tuning
        self.tts.setProperty('rate', 170)   # speed
        self.tts.setProperty('volume', 1.0)

        print("Loading Vosk...")
        self.model = Model("models/vosk")
        self.recognizer = KaldiRecognizer(self.model, 16000)
        print("Vosk loaded")

    def listen_once(self):
        q = queue.Queue()

        def callback(indata, frames, time, status):
            q.put(bytes(indata))

        print("Listening...")
        self.ui.orb.set_state("listening")

        with sd.RawInputStream(
            samplerate=16000,
            blocksize=8000,
            dtype='int16',
            channels=1,
            callback=callback
        ):
            while True:
                data = q.get()

                if self.recognizer.AcceptWaveform(data):
                    result = json.loads(self.recognizer.Result())
                    text = result.get("text", "")
                    break

        self.ui.orb.set_state("thinking")

        if text:
            print("You:", text)
        else:
            print("No speech detected")

        self.ui.orb.set_state("idle")

        return text
    def speak(self, text):
        print("AI:", text)

        self.ui.orb.set_state("speaking")

        self.tts.say(text)
        self.tts.runAndWait()
        self.ui.orb.set_state("idle")