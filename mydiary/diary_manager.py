"""DiaryManager + storage — the class that owns the entry list."""

import json
import os

from .diary_entry import DiaryEntry


class DiaryManager:
    """Manages all entries: add, list, search, delete, insights."""

    def __init__(self, file_path="data/diary.json"):
        self._file_path = file_path
        self._entries = []
        self.load()

    @property
    def entries(self):
        return list(self._entries)

    @property
    def total(self):
        return len(self._entries)

    def add(self, entry):
        self._entries.append(entry)
        self.save()
        return entry

    def delete(self, index):
        """index is 1-based, as shown in the menu. Returns True/False."""
        if 1 <= index <= len(self._entries):
            del self._entries[index - 1]
            self.save()
            return True
        return False

    def search_by_mood(self, mood):
        return [e for e in self._entries if e.mood == mood]

    def search_by_keyword(self, keyword):
        low = (keyword or "").lower()
        return [e for e in self._entries
                if low in e.title.lower() or low in e.content.lower()]

    def search_by_date(self, date_text):
        """date_text like '2026-11-25' — matches the start of created_at."""
        return [e for e in self._entries if e.created_at.startswith(date_text)]

    def mood_counts(self):
        counts = {}
        for e in self._entries:
            counts[e.mood] = counts.get(e.mood, 0) + 1
        return counts

    def dates_with_entries(self):
        return sorted({e.created_at[:10] for e in self._entries})

    # ---- file storage (JSON, no database needed for console) ----
    def save(self):
        os.makedirs(os.path.dirname(self._file_path) or ".", exist_ok=True)
        with open(self._file_path, "w", encoding="utf-8") as f:
            json.dump([e.to_dict() for e in self._entries], f,
                      ensure_ascii=False, indent=2)

    def load(self):
        if not os.path.exists(self._file_path):
            self._entries = []
            return
        try:
            with open(self._file_path, encoding="utf-8") as f:
                data = json.load(f)
            self._entries = [DiaryEntry.from_dict(d) for d in data]
        except (json.JSONDecodeError, KeyError, ValueError):
            self._entries = []
