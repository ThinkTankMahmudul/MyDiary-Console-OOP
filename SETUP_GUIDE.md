# MyDiary Console — Setup Guide: VS Code + Terminal

**Project:** MyDiary-Console-OOP (console version, Python only)
**Where is it?**
- This zip / folder: `mydiary-console-oop/`
- GitHub (separate repo, files going there after you select it in the App):
  https://github.com/ThinkTankMahmudul/MyDiary-Console-OOP
- Web app repo is separate — do not mix them.

## Option 1 — VS Code (recommended for the presentation)

This is the easiest and safest way to show it to the teacher.

### Step 1 — Install (only once)
1. Install Python from https://www.python.org/downloads/
   - Windows install করার সময় **"Add python.exe to PATH"**-এ টিক দিন।
2. Install VS Code from https://code.visualstudio.com/
3. VS Code-এ Python extension install করুন (Extensions → Python → Install)।

### Step 2 — Folder খুলুন
1. Zip extract করুন (বা GitHub থেকে Clone/Download করুন)।
2. VS Code খুলুন → `File > Open Folder` → `mydiary-console-oop` ফোল্ডারটি সিলেক্ট করুন।
3. বামদিকে ফাইলগুলো দেখা যাবে: `main.py`, `mydiary/`, `test_oop.py`, `README.md`।

### Step 3 — Terminal খুলুন
- VS Code-তে `Terminal > New Terminal` ক্লিক করুন,
  অথবা কীবোর্ডে `Ctrl + `` (backtick) চাপুন।
- নিচে একটা টার্মিনাল খুলবে — এটাই console।

### Step 4 — চালান
```bash
python --version
python main.py --demo
python main.py
python test_oop.py
```
- `python` না চললে `python3` লিখে চেষ্টা করুন।
- `--demo` মানে টাইপ না করেই পুরো ডেমো দেখানো।
- `main.py` মানে লাইভ মেনু — নম্বর টাইপ করে Enter চাপুন।

## Option 2 — VS Code ছাড়া, শুধু Terminal (Windows)

1. ফোল্ডারটি খুলুন: `mydiary-console-oop`
2. ভেতরে `run.bat` ফাইলে ডাবল-ক্লিক করুন — Terminal খুলে প্রোগ্রাম চলবে।
3. অথবা নিজে Terminal খুলুন:
   - ফোল্ডারের address bar-এ `cmd` লিখে Enter চাপুন,
   - অথবা `Win + R` → `cmd` → `cd` দিয়ে ফোল্ডারে যান, যেমন:
     ```
     cd Desktop\mydiary-console-oop
     python main.py --demo
     ```

## Option 3 — ব্রাউজার থেকে, কিছু ইনস্টল না করে (GitHub Codespaces)

GitHub-এ ফাইল পুশ হয়ে গেলে:
1. https://github.com/ThinkTankMahmudul/MyDiary-Console-OOP খুলুন
2. সবুজ `Code` বাটন → `Codespaces` ট্যাব → `Create codespace on main`
3. ব্রাউজারেই VS Code + Terminal খুলবে
4. Terminal-এ লিখুন:
   ```bash
   python main.py --demo
   ```

## Option 4 — মোবাইল / অন্য কম্পিউটার

- মোবাইলে সরাসরি Terminal চালানো যায় না — ল্যাপটপেই দেখাতে হবে।
- অন্য কম্পিউটারে শুধু zip / GitHub লিংক নিলেই হবে, Python থাকলেই চলবে।

## Presentation-এর সময় কোনটা ব্যবহার করবেন?

**VS Code (Option 1)** — স্যার কোডও দেখতে পারবেন, Terminal-ও দেখতে পারবেন,
একই স্ক্রিনে। এটাই সবচেয়ে ভালো।

## যদি ভুল হয়

| সমস্যা | সমাধান |
|---|---|
| `python` is not recognized | Python install করার সময় PATH-এ টিক দেননি — Python আবার install করুন, PATH টিক দিয়ে। অথবা `py main.py --demo` লিখুন। |
| `No such file main.py` | Terminal ভুল ফোল্ডারে আছে — VS Code-এ ঠিক ফোল্ডারটি খুলেছেন কি না দেখুন, `dir` / `ls` লিখে `main.py` আছে কি না দেখুন। |
| মেনুতে ভুল নম্বর চাপা | `8` দিয়ে বের হয়ে আবার `python main.py` চালান। |
| ডেটা রিসেট করতে চান | `data/diary.json` খুলে ভেতরে শুধু `[]` লিখে সেভ করুন। |
