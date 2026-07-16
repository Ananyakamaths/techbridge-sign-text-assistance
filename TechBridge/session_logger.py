"""
Session Logger
==============
Saves every recognized gesture to a per-session CSV file.
CSV columns: timestamp, gesture, category, source, description
"""

import os
import csv
import datetime
from config import SESSION_LOG_DIR
from isl_dictionary import get_info


class SessionLogger:
    def __init__(self):
        os.makedirs(SESSION_LOG_DIR, exist_ok=True)
        ts = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.filepath = os.path.join(SESSION_LOG_DIR, f"session_{ts}.csv")
        self._init_file()
        self._count = 0

    def _init_file(self):
        with open(self.filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "gesture", "category",
                             "source", "confidence", "description"])

    def log(self, gesture: str, source: str = "camera", confidence: float = 0.0):
        """Log a gesture detection event."""
        info = get_info(gesture)
        now  = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.filepath, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([now, gesture, info.get("category", "Unknown"),
                             source, f"{confidence:.2f}", info.get("description", "")])
        self._count += 1

    def log_sentence(self, sentence: str, source: str = "sentence"):
        """Log a built sentence."""
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.filepath, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([now, sentence, "Sentence", source, "1.00",
                             "Full sentence spoken by user"])
        self._count += 1

    @property
    def count(self):
        return self._count

    def get_recent(self, n: int = 20):
        """Return last n rows as list of dicts."""
        rows = []
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                rows = list(reader)
        except Exception:
            pass
        return rows[-n:]

    def get_all_sessions(self):
        """Return all session CSV files, most recent first."""
        files = []
        for f in os.listdir(SESSION_LOG_DIR):
            if f.endswith(".csv"):
                files.append(os.path.join(SESSION_LOG_DIR, f))
        return sorted(files, reverse=True)

    def get_session_stats(self):
        """Return summary stats for current session."""
        rows = self.get_recent(1000)
        if not rows:
            return {}
        gestures = [r["gesture"] for r in rows]
        from collections import Counter
        counts = Counter(gestures)
        return {
            "total": len(rows),
            "unique": len(counts),
            "top": counts.most_common(5),
            "file": os.path.basename(self.filepath)
        }
