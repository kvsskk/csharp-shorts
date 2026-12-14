"""Short 14: LINQ deferred execution runs your code twice. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE

DURATION = 25.0
FONT = 44
EDITOR_ROWS = 9
TAG = "LINQ"

BEFORE = """int calls = 0;
int[] nums = [1, 2, 3];
var q = nums.Select(Twice);
var total = q.Sum();
var max = q.Max();
Console.WriteLine($"calls: {calls}");

int Twice(int n)
{ calls++; return n * 2; }"""
AFTER = BEFORE.replace("nums.Select(Twice);", "nums.Select(Twice).ToList();")

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 13.0, "t_end": 13.8, "code": AFTER},
    {"t": 22.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [2, 7, 8]), (10.4, 13.0, [3, 4]), (14.2, 16.8, [2])]
RUNS = [
    {"t": 4.4, "t_end": 13.0, "out": [
        {"t": 5.6, "text": "calls: 6", "color": RED, "mark": "shake"}]},
    {"t": 14.2, "t_end": 22.6, "out": [
        {"t": 15.4, "text": "calls: 3", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.6, "t_end": 13.0, "title": "WHAT HAPPENS", "rows": [
    {"t": 0.0, "h": 66, "segs": [("q is a recipe, not a list", YELLOW, 38)]},
    {"t": 0.6, "h": 62, "segs": [("Sum() -> runs Twice x3", WHITE, 40)]},
    {"t": 1.2, "h": 62, "segs": [("Max() -> runs Twice x3", WHITE, 40)]},
    {"t": 2.0, "h": 66, "segs": [("= 6 calls", RED, 46)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("3 numbers.")], [C("6 calls", RED), C("?")]]),
    (2.4, 4.4, [[C("Twice() should run")], [C("3 times", YELLOW)]]),
    (4.4, 5.6, [[C("Run it")]]),
    (5.6, 7.6, [[C("It ran")], [C("6 times", RED)]]),
    (7.6, 10.4, [[C("LINQ is")], [C("lazy", YELLOW)]]),
    (10.4, 13.0, [[C("Every Sum, Max, Count")], [C("runs it AGAIN", RED)]]),
    (13.0, 14.2, [[C("The fix: ", GREEN), C(".ToList()")]]),
    (14.2, 16.8, [[C("Runs once.")], [C("Saved as a list", GREEN)]]),
    (16.8, 19.6, [[C("Now imagine Twice() is")], [C("a database call", RED)]]),
    (19.6, 22.6, [[C("Save this for your")], [C("next code review", YELLOW)]]),
    (22.6, 99, [[C("...that's how 3 numbers")], [C("made "), C("6 calls", RED)]]),
]
PREVIEW = [0, 3, 6, 10, 13.4, 15.5, 18, 23]
