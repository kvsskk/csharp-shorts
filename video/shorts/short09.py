"""Short 9: NullReferenceException fixed with ?. ?? and ??=. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, CYAN, BLUE

DURATION = 24.0
FONT = 46
EDITOR_ROWS = 7
TAG = "Null safety"

BEFORE = """User user = null;
int len = user.Name.Length;
Console.WriteLine(len);

class User { public string Name; }"""
MID = BEFORE.replace("user.Name.Length;", "user?.Name?.Length ?? 0;")
AFTER = MID.replace("Console.WriteLine(len);\n", 'Console.WriteLine(len);\nuser ??= new User { Name = "Ana" };\nConsole.WriteLine(user.Name);\n')

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 12.6, "t_end": 13.6, "code": MID},
    {"t": 13.8, "t_end": 15.2, "code": AFTER},
    {"t": 21.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [0, 1]), (12.6, 15.4, [1]), (17.6, 19.8, [3])]
RUNS = [
    {"t": 4.4, "t_end": 12.6, "out": [
        {"t": 5.1, "text": "NullReferenceException", "color": RED, "mark": "shake"}]},
    {"t": 15.4, "t_end": 21.6, "out": [
        {"t": 16.0, "text": "0", "color": GREEN, "mark": "tick"},
        {"t": 16.3, "text": "Ana", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.6, "t_end": 12.6, "title": "WHAT HAPPENS", "rows": [
    {"t": 0.0, "h": 70, "segs": [("user = ", WHITE, 44), ("null", BLUE, 44)]},
    {"t": 0.5, "h": 70, "segs": [("null", BLUE, 44), (".Name -> ???", YELLOW, 44)]},
    {"t": 1.4, "h": 70, "segs": [("nothing to read -> crash", RED, 40)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("The most common")], [C("C# crash", RED)]]),
    (2.4, 4.4, [[C("user is "), C("null", BLUE)]]),
    (4.4, 5.1, [[C("Let's run it")]]),
    (5.1, 7.6, [[C("NullReference", RED)], [C("Exception", RED)]]),
    (7.6, 10.2, [[C("You can't read .Name")], [C("from null", YELLOW)]]),
    (10.2, 12.6, [[C("Fix it with")], [C("2 operators", GREEN)]]),
    (12.6, 15.4, [[C("?.", GREEN), C(" = stop if null")], [C("??", GREEN), C(" = use a fallback")]]),
    (15.4, 17.6, [[C("No crash:")], [C("0", GREEN)]]),
    (17.6, 19.8, [[C("??=", GREEN), C(" assigns")], [C("only if it's null")]]),
    (19.8, 21.6, [[C("Save this for your")], [C("next interview", YELLOW)]]),
    (21.6, 99, [[C("...and that's how to")], [C("stop this "), C("crash", RED)]]),
]
PREVIEW = [0, 3, 6, 10, 13.2, 16.5, 18.5, 22]
