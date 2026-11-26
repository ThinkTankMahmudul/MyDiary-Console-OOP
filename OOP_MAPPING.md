# OOP Mapping — MyDiary Console Version

For viva: concept → exact class → exact method / property → what it proves.

| OOP concept | Class | Method / property | Explanation |
|---|---|---|---|
| Classes & Objects | `DiaryEntry`, `TextEntry`, `VoiceEntry`, `PhotoEntry`, `MediaFile`, `DiaryManager` | `DiaryEntry.__init__`, `DiaryManager.add()` | Each diary entry is an object created from a class; `DiaryManager` holds a list of entry objects. |
| Encapsulation | `DiaryEntry` | `__title`, `__content`, `__mood` (private) + `@property` setters in `mydiary/diary_entry.py` | Title, content and mood cannot be changed directly. The setters validate first: empty title is rejected, mood must be one of the 7 allowed moods. |
| Inheritance | `TextEntry`, `VoiceEntry`, `PhotoEntry` inherit `DiaryEntry`; `SimpleAIService`, `DetailedAIService` inherit `BaseAIService` | `super().__init__()` in each subclass | A voice entry reuses everything a diary entry has, and only adds `duration_seconds` + `transcript`. An AI service reuses the `BaseAIService` interface. |
| Polymorphism | `DiaryEntry` family; `BaseAIService` family | `display()`, `get_summary()` overridden in `TextEntry` / `VoiceEntry` / `PhotoEntry`; `analyze_mood()`, `summarize()` implemented differently in `SimpleAIService` vs `DetailedAIService` | Same method name, different output per class. `main.py` calls `entry.get_summary()` without knowing the entry type; swapping `SimpleAIService()` for `DetailedAIService()` needs no other change. |
| Abstraction | `BaseAIService` | `@abstractmethod analyze_mood()`, `@abstractmethod summarize()` in `mydiary/ai_service.py` (uses `abc`) | The abstract class only defines WHAT an AI service must do, not HOW. `BaseAIService()` cannot be created directly — Python raises `TypeError`. |

## Viva — one-line answers

- **Why private `__title`?** So no one can set an empty or invalid title from outside; only the setter can, after validation.
- **Why inheritance for Voice/Photo entries?** They are diary entries too — title, content, mood, date are common. Only the extra fields differ.
- **Where is polymorphism visible in the demo?** `python main.py --demo` — the loop calls `get_summary()` on 3 different entry types and gets 3 different formats.
- **Why an abstract AI service?** So the console keyword service and the web Gemini service share one interface; the manager does not care which one is used.
- **Where is the data?** `data/diary.json` — plain JSON, no database needed for the console version.
