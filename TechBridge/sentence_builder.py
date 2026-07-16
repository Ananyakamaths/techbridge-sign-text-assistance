"""
Sentence Builder
================
Accumulates recognized gesture signs into a sentence.
Supports word-by-word building, undo, clear, and full sentence retrieval.
"""

import time
from config import MAX_SENTENCE_WORDS, SENTENCE_PAUSE_SEC


class SentenceBuilder:
    def __init__(self):
        self._words      = []
        self._last_add_t = 0.0
        self._last_word  = None

    def add_word(self, word: str, force: bool = False):
        """
        Add a word to the sentence.
        Debounced: won't add the same word twice in quick succession unless forced.
        """
        now = time.time()
        if not force:
            if word == self._last_word and now - self._last_add_t < 1.5:
                return False  # duplicate too fast
        if len(self._words) >= MAX_SENTENCE_WORDS:
            return False
        self._words.append(word)
        self._last_word  = word
        self._last_add_t = now
        return True

    def add_space(self):
        """Add a literal space/separator marker."""
        if self._words and self._words[-1] != " ":
            self._words.append(" ")

    def undo(self):
        """Remove last word."""
        if self._words:
            removed = self._words.pop()
            self._last_word = self._words[-1] if self._words else None
            return removed
        return None

    def clear(self):
        """Clear entire sentence."""
        self._words.clear()
        self._last_word = None

    def get_sentence(self):
        """Return current sentence as string."""
        return " ".join(w for w in self._words if w != " ").strip()

    def get_display(self):
        """Return display version (shows building in progress)."""
        if not self._words:
            return "— Type signs to build a sentence —"
        return self.get_sentence()

    def word_count(self):
        return len([w for w in self._words if w != " "])

    def is_empty(self):
        return len(self._words) == 0

    @property
    def words(self):
        return [w for w in self._words if w != " "]
