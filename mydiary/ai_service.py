"""AI service — Abstraction + Inheritance + Polymorphism.

Abstraction: BaseAIService is abstract (abc). It only says WHAT an
AI service must do — analyze_mood() and summarize() — not HOW.
You cannot create a BaseAIService object directly.

Inheritance: SimpleAIService and DetailedAIService both inherit
from BaseAIService.

Polymorphism: both implement the same two methods, but each one
works differently. DiaryManager can use either one with the
same code: service.analyze_mood(text).
"""

from abc import ABC, abstractmethod


class BaseAIService(ABC):
    """Abstract parent. Every AI service must implement these methods."""

    @abstractmethod
    def analyze_mood(self, text):
        """Return one mood word for the given text."""
        pass

    @abstractmethod
    def summarize(self, text):
        """Return a short summary of the given text."""
        pass


class SimpleAIService(BaseAIService):
    """Simple rule-based service (console demo only — not Gemini).

    It looks for happy / sad / stressed keywords in the text.
    In the web version this same BaseAIService is implemented
    by GeminiAIService using the Gemini API.
    """

    _MOOD_WORDS = {
        "Happy": ["happy", "great", "wonderful", "joy", "excited", "good day", "bismillah"],
        "Sad": ["sad", "cry", "lonely", "miss", "bad day"],
        "Stressed": ["stress", "tired", "pressure", "deadline", "exam"],
        "Calm": ["calm", "peace", "relax", "quiet"],
        "Angry": ["angry", "annoyed", "frustrated"],
    }

    def analyze_mood(self, text):
        low = (text or "").lower()
        for mood, words in self._MOOD_WORDS.items():
            if any(w in low for w in words):
                return mood
        return "Thoughtful"

    def summarize(self, text):
        words = (text or "").split()
        if not words:
            return "(empty entry)"
        return " ".join(words[:12]) + ("..." if len(words) > 12 else "")


class DetailedAIService(BaseAIService):
    """Same interface, different behaviour — this is polymorphism.

    It returns the mood with a reason, and a summary with a word count.
    Swap this in for SimpleAIService and main.py needs no change.
    """

    def __init__(self):
        self._simple = SimpleAIService()

    def analyze_mood(self, text):
        mood = self._simple.analyze_mood(text)
        return f"{mood} (detected from keywords in your text)"

    def summarize(self, text):
        words = (text or "").split()
        short = self._simple.summarize(text)
        return f"{short} [{len(words)} words]"
