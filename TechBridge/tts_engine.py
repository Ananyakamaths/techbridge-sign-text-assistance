"""
TTS Engine
==========
Threaded pyttsx3 voice assistant for TechBridge.
- Non-blocking: speech runs in background thread
- Debounce: prevents repeating same word too fast
- Toggle: can be muted/unmuted at runtime
"""

import pyttsx3
import threading
import time


class TTSEngine:
    def __init__(self, rate=160, volume=1.0):
        self._lock      = threading.Lock()
        self._thread    = None
        self._enabled   = True
        self._last_spoken_label = None
        self._last_spoken_time  = 0.0
        self._debounce_sec      = 2.0

        # Initialize engine (must be done before threading)
        self._rate   = rate
        self._volume = volume

    def _speak_worker(self, text: str):
        """Worker function that runs pyttsx3 in its own thread."""
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate",   self._rate)
            engine.setProperty("volume", self._volume)
            # Prefer a female voice if available
            voices = engine.getProperty("voices")
            for v in voices:
                if "female" in v.name.lower() or "zira" in v.id.lower():
                    engine.setProperty("voice", v.id)
                    break
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"[TTS] Error: {e}")

    def speak(self, label: str, prefix: str = ""):
        """
        Speak a gesture label if not debounced and not muted.
        prefix: e.g. "Gesture detected: " — pass "" for sentence mode.
        """
        if not self._enabled:
            return
        now = time.time()
        if (label == self._last_spoken_label and
                now - self._last_spoken_time < self._debounce_sec):
            return

        self._last_spoken_label = label
        self._last_spoken_time  = now

        # Kill previous thread if still running
        if self._thread and self._thread.is_alive():
            pass  # let it finish; pyttsx3 can't be safely killed

        text = f"{prefix}{label}" if prefix else label
        self._thread = threading.Thread(target=self._speak_worker,
                                        args=(text,), daemon=True)
        self._thread.start()

    def speak_sentence(self, sentence: str):
        """Speak a full sentence immediately (bypasses debounce)."""
        if not self._enabled:
            return
        self._last_spoken_label = None  # reset debounce
        t = threading.Thread(target=self._speak_worker, args=(sentence,), daemon=True)
        t.start()

    def speak_now(self, text: str):
        """Speak any text immediately, bypassing debounce."""
        t = threading.Thread(target=self._speak_worker, args=(text,), daemon=True)
        t.start()

    def toggle(self):
        self._enabled = not self._enabled
        return self._enabled

    def set_enabled(self, val: bool):
        self._enabled = val

    @property
    def enabled(self):
        return self._enabled

    def set_debounce(self, seconds: float):
        self._debounce_sec = seconds
