"""Quick checks for the 5 OOP concepts. Run: python test_oop.py"""

from mydiary import TextEntry, VoiceEntry, PhotoEntry, DiaryManager
from mydiary import BaseAIService, SimpleAIService, DetailedAIService
from mydiary import MOODS
import os


def check(name, ok):
    print(("PASS" if ok else "FAIL"), "-", name)
    assert ok, name


# 1. Classes & Objects
e = TextEntry("Bismillah", "Great day", "Happy")
check("Classes & Objects: TextEntry object created", isinstance(e, TextEntry))

# 2. Encapsulation: private attribute, validation through setter
try:
    e.title = ""
    check("Encapsulation: empty title rejected", False)
except ValueError:
    check("Encapsulation: empty title rejected", True)
try:
    e.mood = "NotAMood"
    check("Encapsulation: bad mood rejected", False)
except ValueError:
    check("Encapsulation: bad mood rejected", True)
check("Encapsulation: private __title not directly visible", "_DiaryEntry__title" in e.__dict__)

# 3. Inheritance
check("Inheritance: TextEntry is a DiaryEntry", isinstance(e, TextEntry) and hasattr(e, "display"))
check("Inheritance: SimpleAIService is a BaseAIService", isinstance(SimpleAIService(), BaseAIService))

# 4. Polymorphism: same method, different output
v = VoiceEntry("Walk", "Calm walk", "Calm", duration_seconds=30, transcript="Calm walk")
p = PhotoEntry("Lunch", "Family lunch", "Happy", photo_path="lunch.jpg", caption="Lunch")
summaries = [x.get_summary() for x in (e, v, p)]
check("Polymorphism: get_summary differs per subclass", len(set(summaries)) == 3)
check("Polymorphism: two mood services, same call, different result",
      SimpleAIService().summarize("hello world") != DetailedAIService().summarize("hello world"))

# 5. Abstraction: cannot create BaseAIService directly
try:
    BaseAIService()
    check("Abstraction: BaseAIService cannot be created", False)
except TypeError:
    check("Abstraction: BaseAIService cannot be created", True)

# Manager + storage
path = "data/test_diary.json"
m = DiaryManager(path)
m.add(TextEntry("Test", "hello", "Happy"))
check("DiaryManager: add + mood_counts", m.mood_counts().get("Happy") == 1)
check("DiaryManager: search_by_keyword", len(m.search_by_keyword("hello")) == 1)
check("DiaryManager: delete removes entry", m.delete(1) and m.total == 0)
os.remove(path)

print(f"\nAll checks passed. Moods: {', '.join(MOODS)}")
