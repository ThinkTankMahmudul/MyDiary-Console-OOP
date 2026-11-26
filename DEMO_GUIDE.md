# MyDiary Console — Demo Guide (Solo Presentation)

**For:** Mahmudul Hasan (solo / individual team)
**Proposal:** Approved / OK
**Presentation:** Next week — Sunday 29 Nov 2026 or Tuesday 1 Dec 2026
**Time needed:** 5 minutes

## 1. Console আসলে কী? — সহজ করে

Console মানে **টার্মিনাল** — কালো / সাদা একটা স্ক্রিন, যেখানে লেখা আসে,
আপনি কীবোর্ডে টাইপ করে Enter চাপেন। কোনো বাটন, ছবি, ওয়েবসাইট নেই।

স্যার যেটা বলেছেন, ঠিক সেটাই — **মোবাইলে USSD কোডের মতো।**

মোবাইলে যেমন:
```
*123# ডায়াল করলেন
→ মেনু আসলো: 1. Balance  2. Pack  3. Exit
→ 1 চাপলেন → ব্যালেন্স দেখালো
```

Console-এ ঠিক একই জিনিস:
```
python main.py চালালেন
→ মেনু আসলো: 1. New text entry  2. New voice entry ... 8. Exit
→ 1 টাইপ করে Enter চাপলেন → টাইটেল চাইলো → লিখলেন → সেভ হলো
```

পার্থক্য শুধু এটুকু — মোবাইলে ডায়াল করেন, এখানে টার্মিনালে কমান্ড লেখেন।
ভেতরের কাজ একই: **মেনু দেখা → নম্বর দেওয়া → কাজ হওয়া।**

## 2. চালানোর আগে — 1 মিনিটের প্রস্তুতি

1. VS Code খুলুন → ফোল্ডার খুলুন `mydiary-console-oop`
2. Terminal খুলুন: `Terminal > New Terminal` (বা `Ctrl + ` `)
3. চেক করুন Python আছে কি না:
   ```
   python --version
   ```
   `Python 3.10` বা তার বেশি দেখালেই হবে। না দেখালে `python3 --version` লিখুন।

## 3. স্যারকে দেখানোর 5 মিনিটের ডেমো — ঠিক এই অর্ডারে

### Step 0 — পরিচয় (30 সেকেন্ড, টাইপ করতে হবে না)
বলুন: "স্যার, এটা MyDiary — AI-powered personal diary-র console version।
একই diary idea, শুধু টার্মিনালে চলে, যাতে ৫টা OOP concept পরিষ্কার দেখা যায়।"

### Step 1 — Demo চালান (1 মিনিট)
টার্মিনালে লিখুন:
```
python main.py --demo
```
যা দেখাবে: ৩টা এন্ট্রি (Text / Voice / Photo), Total 3, Happy 2 / Calm 1,
আর একই `get_summary()` মেথড ৩ রকম আউটপুট দিচ্ছে — এটাই Polymorphism।
বলুন: "স্যার, `--demo` মানে টাইপ না করেই পুরো প্রজেক্টটা একবারে দেখানো।"

### Step 2 — লাইভ একটা এন্ট্রি লিখুন (1.5 মিনিট)
টার্মিনালে লিখুন:
```
python main.py
```
তারপর:
- `1` → Enter (New text entry)
- Title: `Bismillah`
- Entry: `Today was a great day, I feel happy.`
- AI suggestion আসবে: `Happy` → শুধু Enter চাপুন (accept)
- `Saved!` দেখাবে

তারপর `4` → Enter — সব এন্ট্রি দেখাবে। আপনার নতুন এন্ট্রিটা ওখানে থাকবে।
বলুন: "AI মুড সাজেস্ট করে, আমি accept করি — ওয়েব অ্যাপেও একই idea ছিল।"

### Step 3 — খোঁজা আর ইনসাইটস (1 মিনিট)
- `5` → `Happy` → শুধু Happy এন্ট্রিগুলো দেখাবে
- `6` → `Bismillah` → কীওয়ার্ড দিয়ে খুঁজবে
- `7` → Total, Mood counts, Dates দেখাবে
- `8` → বের হওয়া

### Step 4 — OOP প্রমাণ (1 মিনিট)
টার্মিনালে লিখুন:
```
python test_oop.py
```
১১টা লাইনে `PASS` আসবে। বলুন: "স্যার, এটা ৫টা concept-এর চেক —
Classes, Encapsulation, Inheritance, Polymorphism, Abstraction — সব PASS।"

তারপর `OOP_MAPPING.md` খুলে টেবিলটা দেখান।

### Step 5 — শেষ কথা (30 সেকেন্ড)
বলুন: "ডেটা `data/diary.json` ফাইলে সেভ থাকে। কোনো ডেটাবেস, ইন্টারনেট,
লগইন লাগে না। একা করেছি, তাই পুরো কোডটা আমি বুঝি — যেকোনো ফাইল খুলে
জিজ্ঞেস করলে বলতে পারবো।"

## 4. যদি কিছু ভুল হয় — ব্যাকআপ প্ল্যান

| সমস্যা | কী করবেন |
|---|---|
| `python` চেনে না | `python3 main.py --demo` লিখুন |
| টার্মিনালে ভুল টাইপ হয়ে গেছে | ভয় নেই, `8` দিয়ে বের হয়ে আবার `python main.py` চালান |
| ডেটা বেশি জমে গেছে | `data/diary.json` খুলে `[]` লিখে সেভ করুন, আবার demo চালান |
| লাইভ ডেমোতে আটকে গেলেন | শুধু `python main.py --demo` চালান — এটাই পুরো ডেমো |

## 5. Viva-তে স্যার যা জিজ্ঞেস করতে পারেন

- **Console কী?** — টার্মিনালে লেখা দিয়ে চালানো প্রোগ্রাম, USSD মেনুর মতো।
- **Encapsulation কোথায়?** — `DiaryEntry`-তে `__title`, `__mood` প্রাইভেট;
  খালি টাইটেল বা ভুল মুড setter reject করে।
- **Inheritance কোথায়?** — `TextEntry`, `VoiceEntry`, `PhotoEntry` —
  সবাই `DiaryEntry` থেকে এসেছে।
- **Polymorphism কোথায়?** — একই `get_summary()` / `display()` —
  Text, Voice, Photo — তিনজনের আউটপুট তিন রকম।
- **Abstraction কোথায়?** — `BaseAIService` — `abc` দিয়ে বানানো;
  সরাসরি বানানো যায় না, শুধু `analyze_mood()` আর `summarize()`-এর নিয়ম দেয়।
- **AI কি আসল Gemini?** — না, console-এ keyword-based demo service।
  ওয়েব version-এ একই `BaseAIService`-এর Gemini implementation আছে।

## 6. ফাইলগুলো

- `main.py` — মেনু + demo
- `mydiary/diary_entry.py` — Entry ক্লাসগুলো
- `mydiary/diary_manager.py` — Add / Search / Insights + JSON save
- `mydiary/ai_service.py` — Abstract AI service + 2 implementation
- `test_oop.py` — 11টা PASS/FAIL চেক
- `OOP_MAPPING.md` — Viva টেবিল
- `README.md` — চালানোর নিয়ম
