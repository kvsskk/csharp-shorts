"""Short 13: readonly field + mutable struct = hidden defensive copy. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, BLUE

DURATION = 25.0
FONT = 44
EDITOR_ROWS = 11
TAG = "Structs"

BEFORE = """var h = new Holder();
h.c.Inc(); h.c.Inc();
Console.WriteLine(h.c.N);

class Holder {
    public readonly Counter c;
}
struct Counter {
    public int N;
    public void Inc() => N++;
}"""
AFTER = BEFORE.replace("public readonly Counter c;", "public Counter c;")

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 13.0, "t_end": 13.8, "code": AFTER},
    {"t": 22.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [1]), (7.6, 13.0, [5]), (14.2, 16.8, [5])]
RUNS = [
    {"t": 4.4, "t_end": 13.0, "out": [{"t": 5.0, "text": "0", "color": RED, "mark": "shake"}]},
    {"t": 14.2, "t_end": 22.6, "out": [{"t": 14.8, "text": "2", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.6, "t_end": 13.0, "title": "WHAT C# DOES", "rows": [
    {"t": 0.0, "h": 62, "segs": [("c is readonly, so", WHITE, 40)]},
    {"t": 0.4, "h": 70, "segs": [("C# makes a COPY", YELLOW, 44)]},
    {"t": 1.2, "h": 62, "segs": [("Inc() changes the copy", WHITE, 40)]},
    {"t": 2.0, "h": 66, "segs": [("the real c stays 0", RED, 40)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("Called Inc() twice.")], [C("It prints "), C("0", RED)]]),
    (2.4, 4.4, [[C("No errors.")], [C("No warnings.")]]),
    (4.4, 5.0, [[C("Run it")]]),
    (5.0, 7.6, [[C("0", RED), C("?!")], [C("Where did my +2 go?")]]),
    (7.6, 10.4, [[C("readonly", BLUE), C(" field +")], [C("mutable struct")]]),
    (10.4, 13.0, [[C("= a hidden")], [C("defensive copy", YELLOW)]]),
    (13.0, 14.2, [[C("The fix:", GREEN)]]),
    (14.2, 16.8, [[C("Drop readonly...")], [C("now it's 2", GREEN)]]),
    (16.8, 19.6, [[C("Best fix: make")], [C("structs immutable", GREEN)]]),
    (19.6, 22.6, [[C("Even senior devs")], [C("miss this one", YELLOW)]]),
    (22.6, 99, [[C("...that's why it")], [C("printed "), C("0", RED)]]),
]
PREVIEW = [0, 3, 6, 10, 13.4, 15.5, 18, 23]
