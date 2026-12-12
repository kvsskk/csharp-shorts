"""Short 7: foreach that modifies its own list crashes. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, CYAN

DURATION = 24.0
FONT = 46
EDITOR_ROWS = 4
TAG = "foreach"

BEFORE = """var nums = new List<int> { 1, 2, 3 };
foreach (var n in nums)
    if (n == 2) nums.Remove(n);
Console.WriteLine(string.Join(",", nums));"""
AFTER = """var nums = new List<int> { 1, 2, 3 };
nums.RemoveAll(n => n == 2);
Console.WriteLine(string.Join(",", nums));"""

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 12.6, "t_end": 14.4, "code": AFTER},
    {"t": 21.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [2]), (14.8, 17.4, [1])]
RUNS = [
    {"t": 4.4, "t_end": 12.6, "out": [
        {"t": 5.1, "text": "InvalidOperationException", "color": RED, "mark": "shake"},
        {"t": 5.4, "text": "Collection was modified", "color": RED}]},
    {"t": 14.8, "t_end": 21.6, "out": [{"t": 15.4, "text": "1,3", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.6, "t_end": 12.6, "title": "WHAT HAPPENS", "rows": [
    {"t": 0.0, "h": 66, "segs": [("foreach is reading nums", WHITE, 40)]},
    {"t": 0.5, "h": 66, "segs": [("Remove(2) changes nums", YELLOW, 40)]},
    {"t": 1.2, "h": 66, "segs": [("next step: list changed!", RED, 40)]},
    {"t": 2.6, "h": 70, "segs": [("-> exception", RED, 48)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("This loop")], [C("CRASHES", RED)]]),
    (2.4, 4.4, [[C("It just removes")], [C("the number 2...", YELLOW)]]),
    (4.4, 5.1, [[C("Let's run it")]]),
    (5.1, 7.6, [[C("Crash!", RED)], [C("Collection was modified")]]),
    (7.6, 10.2, [[C("You can't change a list")], [C("while foreach reads it", YELLOW)]]),
    (10.2, 12.6, [[C("The enumerator")], [C("notices and throws", RED)]]),
    (12.6, 14.8, [[C("The fix: ", GREEN), C("RemoveAll")]]),
    (14.8, 17.4, [[C("One line.")], [C("No crash", GREEN)]]),
    (17.4, 19.6, [[C("Or use a "), C("for", YELLOW), C(" loop")], [C("going backwards", YELLOW)]]),
    (19.6, 21.6, [[C("Save this for your")], [C("next interview", YELLOW)]]),
    (21.6, 99, [[C("...that's why")], [C("this loop "), C("crashes", RED)]]),
]
PREVIEW = [0, 3, 6, 10, 13.6, 16, 18, 22]
