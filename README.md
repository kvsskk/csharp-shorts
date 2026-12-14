# csharp-shorts

Ready-to-record demo code for C# YouTube Shorts. One small .NET 8 console app per Short.
Every app has a **Before** scene and an **After** scene, so you can show the problem, then the fix.

## One-time setup

1. Install the [.NET 8 SDK](https://dotnet.microsoft.com/download/dotnet/8.0) and [VS Code](https://code.visualstudio.com/) with the **C# Dev Kit** extension.
2. Clone this repo and open the folder in VS Code:
   ```
   git clone https://github.com/kvsskk/csharp-shorts.git
   code csharp-shorts
   ```
3. `.vscode/settings.json` already turns on "recording mode": dark theme, font size 28, no minimap, no line numbers.
4. Open the terminal in VS Code (Ctrl + `) and test one:
   ```
   dotnet run --project Short01-ReferenceEquality
   ```

## How to switch scenes

| What you want | Command |
|---|---|
| Before scene (the problem) | `dotnet run --project <folder>` |
| After scene (the fix) | `dotnet run --project <folder> -p:Scene=After` |

Open `Before.cs` or `After.cs` in the editor so the code on screen matches the output.

---

## Short 1: "Your C# code is lying to you 🤯"

Folder: `Short01-ReferenceEquality`

| Scene | File | Output |
|---|---|---|
| Before | `Before.cs` | `False` |
| After | `After.cs` | `True` `True` |

**Recording checklist**
- [ ] **0–2s hook:** `Before.cs` open, hook text overlay: *"This C# code prints FALSE. Why?"*
- [ ] Run `dotnet run --project Short01-ReferenceEquality` → zoom on **False**.
- [ ] **2–20s explain:** highlight `(object)a == (object)b`. Say: *"Cast to object, and == compares references, not text. `new string` makes a second copy at a new address."*
- [ ] **Fix:** switch to `After.cs`. Run `dotnet run --project Short01-ReferenceEquality -p:Scene=After` → **True True** ✅. Say: *"Use Equals, or keep them as string, and == compares the text."*
- [ ] **Loop ending:** *"…and that's why it said FALSE."* Cut straight back to the hook frame.

---

## Short 2: "Delete 10+ lines with ONE C# feature"

Folder: `Short02-Records`

| Scene | File | Output |
|---|---|---|
| Before | `Before.cs` (a 20‑line class) | `True` / `User { Name = Ana, Age = 25 }` |
| After | `After.cs` (one‑line `record`) | `True` / `User { Name = Ana, Age = 25 }` |

Same output both times. That is the whole point of the Short.

**Recording checklist**
- [ ] **Hook:** `Before.cs` open, scroll slowly through the class. Text: *"Watch me delete all of this."*
- [ ] Run `dotnet run --project Short02-Records` → show the 2 output lines.
- [ ] **Delete:** select the whole `class User { ... }` and delete it (add a swipe/whoosh in editing). Type `public record User(string Name, int Age);` (or cut to `After.cs`).
- [ ] Run `dotnet run --project Short02-Records -p:Scene=After` → **same output**.
- [ ] **Punchline:** *"Same thing. Immutable, value equality, ToString for free."*
- [ ] **CTA:** *"Save this before your next interview."*

---

## Short 3: "Interview question 90% get wrong"

Folder: `Short03-TaskLoop`

| Scene | File | Output |
|---|---|---|
| Before | `Before.cs` | `333` (almost every run) |
| After | `After.cs` | `0`, `1`, `2` in random order, e.g. `021`, `102` |
| Bonus | `Ordered.cs` | `012` every time |

> **Accuracy note:** the original script said "random order, maybe 012". That is not what this code does.
> A `for` loop has **one** `i` shared by every lambda. By the time the tasks run, the loop has finished and `i` is 3,
> so it prints **333**. That's a better twist anyway: nobody guesses 333.

**Recording checklist**
- [ ] **Hook:** `Before.cs` open. Text: *"Senior devs fail this. Guess the output 👇"*
- [ ] On-screen countdown 3‑2‑1 (add in CapCut).
- [ ] Run `dotnet run --project Short03-TaskLoop` → reveal **333**. Say: *"Not 012! Every lambda captures the SAME `i`. When the tasks run, the loop is done and `i` is 3."*
- [ ] **Fix:** show `After.cs` (`int copy = i;`). Run `dotnet run --project Short03-TaskLoop -p:Scene=After` → `021` or similar. Say: *"Now each task gets its own copy. But the tasks run in parallel, so the order is random."*
- [ ] **Bonus:** show `Ordered.cs`. Run `dotnet run --project Short03-TaskLoop -p:Scene=Ordered` → **012**. Say: *"Need order? `await` each one."*
- [ ] **CTA:** *"Comment your answer BEFORE the reveal."*

Tip: the After output changes each run. Run it 2–3 times on camera to show the order is random.

---

## Recording tips (all Shorts)
- Record at 1080×1920 (vertical), or record the screen and crop to 9:16 in CapCut.
- First frame = hook text. No intro.
- Burn in captions (CapCut auto‑captions) and add a whoosh on every cut.
- Title: curiosity + "C#". Hashtags: `#csharp #dotnet #coding #programming #shorts`

## Faceless video generator

`video/make_short01.py` renders Short 1 as a finished 1080x1920 MP4 (animated editor, terminal, burned-in captions, generated music and sound effects). No camera or voice needed.

```
pip install pillow numpy   # ffmpeg must be on PATH
python3 video/make_short01.py short01.mp4
```

Copy the file and change `BEFORE`, `AFTER`, `CAPTIONS` and the timeline constants to make the next Short.
