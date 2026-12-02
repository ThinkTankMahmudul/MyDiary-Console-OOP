# MyDiary — Personal Diary & Memory Vault (Console Version)

Python OOP Lab Project.

A console-based personal diary. You can create, view, search and delete
diary entries, voice memories and photo memories, and see mood insights.
Data is saved in `data/diary.json`.

## How to run

```bash
python main.py          # interactive menu
python main.py --demo   # scripted demo, no typing needed
python test_oop.py      # checks all 5 OOP concepts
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
8. Delete entry
9. Exit
```

Moods: Happy, Calm, Excited, Sad, Stressed, Angry, Thoughtful.

## Project structure

```
mydiary-console-oop/
├── main.py                  # console menu + demo mode
├── test_oop.py              # checks for the 5 OOP concepts
├── mydiary/
│   ├── __init__.py
│   ├── diary_entry.py       # DiaryEntry, TextEntry, VoiceEntry, PhotoEntry, MediaFile
│   ├── diary_manager.py     # DiaryManager: add / search / delete / insights / JSON save
│   └── ai_service.py        # BaseAIService, SimpleAIService, DetailedAIService
├── data/
│   └── diary.json           # saved entries
├── README.md
└── OOP_MAPPING.md           # concept -> class -> method table
```

## How to show it

1. Open a terminal in this folder and run `python main.py --demo`.
   It adds 3 entries (text / voice / photo) and shows mood insights.
2. Then run `python main.py` and add one entry live.
3. Run `python test_oop.py` — 12 checks, all PASS.
