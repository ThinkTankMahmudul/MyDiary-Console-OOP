# MyDiary — AI-Powered Personal Diary & Memory Vault (Console Version)

Python OOP Lab Project — DIU CSE Lab of Java and Python with OOP.
**Python only. No Java. No web framework. No database. No internet needed.**

A console-based personal diary where the owner can create, view, search,
edit (via delete + re-add) and analyse diary entries, voice memories and
photo memories. Data is saved in `data/diary.json`.

This is the console version of the same MyDiary / MyDimension idea as the
web app: same diary concept, same moods, same AI-suggests-mood idea —
simplified so the teacher can run and check it directly in the terminal.

## How to run

```bash
python main.py          # interactive menu
python main.py --demo   # scripted demo, no typing needed (best for viva)
python test_oop.py      # checks all 5 OOP concepts — all should PASS
```

Python 3.10+ is enough. No packages to install.

## Menu

```
1. New text entry
2. New voice entry
3. New photo entry
4. Show all entries
5. Search by mood
6. Search by keyword
7. Mood insights
8. Exit
```

Moods: Happy, Calm, Excited, Sad, Stressed, Angry, Thoughtful.

## Project structure

```
mydiary-console-oop/
├── main.py                  # console menu + demo mode
├── test_oop.py              # PASS/FAIL checks for the 5 OOP concepts
├── mydiary/
│   ├── __init__.py
│   ├── diary_entry.py       # DiaryEntry, TextEntry, VoiceEntry, PhotoEntry, MediaFile
│   ├── diary_manager.py     # DiaryManager: add / search / delete / insights / JSON save
│   └── ai_service.py        # BaseAIService (abstract), SimpleAIService, DetailedAIService
├── data/
│   └── diary.json           # saved entries (created automatically)
├── README.md
└── OOP_MAPPING.md           # concept -> class -> method table for viva
```

## How to show it to the teacher

1. In the lab, open a terminal in this folder and run `python main.py --demo`.
   It adds 3 entries (text / voice / photo), shows mood insights, and shows
   polymorphism — the same `get_summary()` call giving a different result
   for each entry type.
2. Then run `python main.py` and add one entry live, so the teacher sees
   the AI mood suggestion and the menu working.
3. Run `python test_oop.py` — 11 checks, all PASS.
4. Open `OOP_MAPPING.md` for the viva: every concept with its exact
   class and method.

## Team division (2–3 members)

- Member 1: `DiaryManager` + JSON storage + search / insights
- Member 2: Entry classes (`DiaryEntry` family) + console menu in `main.py`
- Member 3: AI service (`BaseAIService` family) + testing + report / presentation

Every member must understand the complete implementation (lab requirement).

## Note on AI

The console `SimpleAIService` is a simple keyword-based demo, not Gemini.
In the web version of MyDiary the same `BaseAIService` is implemented by
`GeminiAIService` using the Gemini API. The console version keeps the same
abstract interface so the OOP design is identical.
