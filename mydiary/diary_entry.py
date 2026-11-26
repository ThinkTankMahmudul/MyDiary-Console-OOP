"""DiaryEntry classes — Classes & Objects, Encapsulation, Inheritance,
Polymorphism (display / get_summary are overridden in subclasses).

Easy example: one diary entry = one object.
TextEntry, VoiceEntry and PhotoEntry are all DiaryEntry objects,
but each one displays itself in its own way.
"""

from datetime import datetime

MOODS = ["Happy", "Calm", "Excited", "Sad", "Stressed", "Angry", "Thoughtful"]


class DiaryEntry:
    """Base class for every diary entry.

    Encapsulation: title, content and mood are private (__title ...).
    Outside code cannot change them directly — it must go through
    the @property setters, which validate the value first.
    """

    def __init__(self, title, content, mood="Calm", created_at=None):
        self.__title = None
        self.__content = None
        self.__mood = None
        self.title = title          # goes through the setter -> validation
        self.content = content
        self.mood = mood
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M")

    # ---- title (encapsulation) ----
    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, value):
        if not value or not str(value).strip():
            raise ValueError("Title cannot be empty.")
        self.__title = str(value).strip()

    # ---- content (encapsulation) ----
    @property
    def content(self):
        return self.__content

    @content.setter
    def content(self, value):
        self.__content = str(value or "").strip()

    # ---- mood (encapsulation + validation) ----
    @property
    def mood(self):
        return self.__mood

    @mood.setter
    def mood(self, value):
        if value not in MOODS:
            raise ValueError(f"Mood must be one of {MOODS}, got '{value}'.")
        self.__mood = value

    # ---- polymorphism: subclasses override these two methods ----
    def display(self):
        """Show this entry. Each subclass shows itself differently."""
        return f"[{self.created_at}] {self.title} | Mood: {self.mood}\n{self.content}"

    def get_summary(self):
        """One-line summary. Subclasses override it."""
        text = self.content[:60]
        return f"{self.title}: {text}..." if len(self.content) > 60 else f"{self.title}: {text}"

    def to_dict(self):
        return {
            "type": "DiaryEntry",
            "title": self.title,
            "content": self.content,
            "mood": self.mood,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        kind = data.get("type", "DiaryEntry")
        if kind == "VoiceEntry":
            return VoiceEntry(data["title"], data["content"], data["mood"],
                              data.get("created_at"),
                              data.get("duration_seconds", 0),
                              data.get("transcript", ""))
        if kind == "PhotoEntry":
            return PhotoEntry(data["title"], data["content"], data["mood"],
                              data.get("created_at"),
                              data.get("photo_path", ""),
                              data.get("caption", ""))
        return TextEntry(data["title"], data["content"], data["mood"],
                         data.get("created_at"))


class TextEntry(DiaryEntry):
    """A normal written entry. Inherits everything from DiaryEntry."""

    def display(self):
        return f"📝 TEXT  [{self.created_at}] {self.title} | Mood: {self.mood}\n{self.content}"

    def get_summary(self):
        return f"Text: {self.title} ({self.mood})"

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "TextEntry"
        return data


class VoiceEntry(DiaryEntry):
    """A voice memory. Adds duration + transcript on top of DiaryEntry."""

    def __init__(self, title, content, mood="Calm", created_at=None,
                 duration_seconds=0, transcript=""):
        super().__init__(title, content, mood, created_at)
        self.__duration_seconds = int(duration_seconds)
        self.__transcript = str(transcript or "")

    @property
    def duration_seconds(self):
        return self.__duration_seconds

    @property
    def transcript(self):
        return self.__transcript

    def display(self):
        return (f"🎙️ VOICE [{self.created_at}] {self.title} | Mood: {self.mood} "
                f"| {self.duration_seconds}s\nTranscript: {self.transcript or self.content}")

    def get_summary(self):
        return f"Voice ({self.duration_seconds}s): {self.title} ({self.mood})"

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "VoiceEntry"
        data["duration_seconds"] = self.duration_seconds
        data["transcript"] = self.transcript
        return data


class PhotoEntry(DiaryEntry):
    """A photo memory. Adds photo path + caption on top of DiaryEntry."""

    def __init__(self, title, content, mood="Calm", created_at=None,
                 photo_path="", caption=""):
        super().__init__(title, content, mood, created_at)
        self.__photo_path = str(photo_path or "")
        self.__caption = str(caption or "")

    @property
    def photo_path(self):
        return self.__photo_path

    @property
    def caption(self):
        return self.__caption

    def display(self):
        return (f"📷 PHOTO [{self.created_at}] {self.title} | Mood: {self.mood}\n"
                f"Photo: {self.photo_path or '(no file)'} | Caption: {self.caption}")

    def get_summary(self):
        return f"Photo: {self.title} ({self.mood}) — {self.caption}"

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "PhotoEntry"
        data["photo_path"] = self.photo_path
        data["caption"] = self.caption
        return data


class MediaFile:
    """A file attached to an entry (photo / audio). Simple class + object."""

    def __init__(self, file_name, media_type, file_size=0):
        self.__file_name = str(file_name)
        self.__media_type = media_type  # 'photo' or 'audio'
        self.__file_size = int(file_size)

    @property
    def file_name(self):
        return self.__file_name

    @property
    def media_type(self):
        return self.__media_type

    def display(self):
        return f"{self.media_type}: {self.file_name} ({self.__file_size} bytes)"
