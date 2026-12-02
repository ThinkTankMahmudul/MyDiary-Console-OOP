"""MyDiary — Console Version (Python OOP Lab)

Run:  python main.py
Demo: python main.py --demo     (no typing needed, shows all features)

Menu:
  1. New text entry      2. New voice entry     3. New photo entry
  4. Show all entries    5. Search by mood      6. Search by keyword
  7. Mood insights       8. Delete entry        9. Exit

Python only. No Java, no web, no database, no internet needed.
Data is saved in data/diary.json.
"""

import sys

from mydiary import (
    TextEntry, VoiceEntry, PhotoEntry, MOODS,
    DiaryManager, SimpleAIService, DetailedAIService,
)


def show_menu():
    print("\n===== MyDiary — Personal Diary & Memory Vault =====")
    print("1. New text entry")
    print("2. New voice entry")
    print("3. New photo entry")
    print("4. Show all entries")
    print("5. Search by mood")
    print("6. Search by keyword")
    print("7. Mood insights")
    print("8. Delete entry")
    print("9. Exit")


def show_entries(entries, pause=True):
    if not entries:
        print("No entries yet. Write your first memory (option 1).")
        return
    for i, e in enumerate(entries, start=1):
        print(f"\n--- {i} of {len(entries)} ---")
        print(e.display())
        print("Summary:", e.get_summary())
        # Many entries scroll off the screen, so pause every 5 entries.
        if pause and i % 5 == 0 and i < len(entries):
            try:
                input("\n--- Press Enter to see the next entries ---")
            except EOFError:
                pass


def ask_mood(ai, content):
    """Suggests a mood from the text; the owner decides."""
    suggested = ai.analyze_mood(content)
    print(f"Suggested mood: {suggested}")
    print(f"Moods: {', '.join(MOODS)}")
    choice = input("Accept suggestion? (Enter = yes, or type another mood): ").strip()
    if not choice:
        # strip the "(detected...)" part if DetailedAIService was used
        return suggested.split(" (")[0]
    if choice in MOODS:
        return choice
    print("Unknown mood, using suggestion.")
    return suggested.split(" (")[0]


def run_demo(manager, ai):
    """Scripted demo for the teacher / viva — no input needed."""
    print("=== DEMO: adding 3 entries ===")
    manager.add(TextEntry("Bismillah", "Today I started my diary. It was a great day.", "Happy"))
    manager.add(VoiceEntry("Morning walk", "Walked in the park", "Calm",
                           duration_seconds=45, transcript="Walked in the park, feeling calm."))
    manager.add(PhotoEntry("Family photo", "Photo from lunch", "Happy",
                           photo_path="photos/lunch.jpg", caption="Lunch with family"))
    show_entries(manager.entries, pause=False)
    print("\n=== DEMO: mood insights ===")
    print("Total:", manager.total)
    print("Mood counts:", manager.mood_counts())
    print("Dates with entries:", manager.dates_with_entries())
    print("\n=== DEMO: polymorphism — same method, different output ===")
    for e in manager.entries:
        print(type(e).__name__, "->", e.get_summary())
    print("\n=== DEMO: Mood service (same interface, two services) ===")
    text = "Today was a great day, I feel happy."
    print("SimpleAIService:  ", SimpleAIService().analyze_mood(text), "|", SimpleAIService().summarize(text))
    print("DetailedAIService:", DetailedAIService().analyze_mood(text), "|", DetailedAIService().summarize(text))
    print("\nDemo finished. Data saved in data/diary.json")


def main():
    manager = DiaryManager()
    ai = SimpleAIService()  # swap to DetailedAIService() — main.py needs no other change
    if "--demo" in sys.argv:
        run_demo(manager, ai)
        return

    print("Hello, welcome back to MyDiary!")
    while True:
        show_menu()
        choice = input("Choose 1-9: ").strip()
        if choice == "1":
            title = input("Title: ").strip()
            content = input("Write your entry: ").strip()
            try:
                mood = ask_mood(ai, content)
                manager.add(TextEntry(title, content, mood))
                print("Saved!")
            except ValueError as e:
                print("Could not save:", e)
        elif choice == "2":
            title = input("Title: ").strip()
            transcript = input("Transcript (what you said): ").strip()
            try:
                secs = int(input("Duration in seconds: ").strip() or "0")
            except ValueError:
                secs = 0
            try:
                mood = ask_mood(ai, transcript)
                manager.add(VoiceEntry(title, transcript, mood,
                                       duration_seconds=secs, transcript=transcript))
                print("Voice memory saved!")
            except ValueError as e:
                print("Could not save:", e)
        elif choice == "3":
            title = input("Title: ").strip()
            path = input("Photo file name/path: ").strip()
            caption = input("Caption: ").strip()
            try:
                mood = ask_mood(ai, caption)
                manager.add(PhotoEntry(title, caption, mood,
                                       photo_path=path, caption=caption))
                print("Photo memory saved!")
            except ValueError as e:
                print("Could not save:", e)
        elif choice == "4":
            show_entries(manager.entries)
        elif choice == "5":
            mood = input(f"Mood ({', '.join(MOODS)}): ").strip()
            show_entries(manager.search_by_mood(mood))
        elif choice == "6":
            word = input("Keyword: ").strip()
            show_entries(manager.search_by_keyword(word))
        elif choice == "7":
            print("Total entries:", manager.total)
            print("Mood counts:", manager.mood_counts())
            print("Dates with entries:", manager.dates_with_entries())
        elif choice == "8":
            show_entries(manager.entries)
            if not manager.entries:
                continue
            try:
                num = int(input("Delete which entry number? ").strip())
            except ValueError:
                print("Please type a number.")
                continue
            if manager.delete(num):
                print("Deleted!")
            else:
                print("No entry with that number.")
        elif choice == "9":
            print("Goodbye! Your memories are saved.")
            break
        else:
            print("Please choose 1-9.")


if __name__ == "__main__":
    main()
