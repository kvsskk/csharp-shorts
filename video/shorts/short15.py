"""Short 15: list patterns (C# 11). Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, CYAN, ORANGE

DURATION = 24.0
FONT = 46
EDITOR_ROWS = 4
TAG = "C# 11"

BEFORE = """int[] a = [1, 5, 9];
if (a.Length >= 2 && a[0] == 1)
    Console.WriteLine($"last = {a[^1]}");"""
AFTER = """int[] a = [1, 5, 9];
if (a is [1, .., var last])
    Console.WriteLine($"last = {last}");"""

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 7.0, "t_end": 8.8, "code": AFTER},
    {"t": 21.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.6, [1, 2]), (9.4, 14.4, [1])]
RUNS = [
    {"t": 4.6, "t_end": 7.0, "out": [{"t": 5.2, "text": "last = 9", "color": WHITE}]},
    {"t": 14.4, "t_end": 16.4, "out": [{"t": 15.0, "text": "last = 9", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 16.4, "t_end": 21.6, "title": "MORE PATTERNS", "rows": [
    {"t": 0.0, "h": 64, "segs": [("[]          ", CYAN, 38), ("-> empty", WHITE, 38)]},
    {"t": 0.4, "h": 64, "segs": [("[_, _]      ", CYAN, 38), ("-> exactly 2", WHITE, 38)]},
    {"t": 0.8, "h": 64, "segs": [("[var x, ..] ", CYAN, 38), ("-> first item", WHITE, 38)]},
    {"t": 1.2, "h": 64, "segs": [("[.., > 100] ", CYAN, 38), ("-> ends big", WHITE, 38)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("C# can match arrays")], [C("like a shape", YELLOW)]]),
    (2.4, 4.6, [[C("The old way:")], [C("Length. Index. "), C("^1", YELLOW)]]),
    (4.6, 7.0, [[C("Works...")], [C("but it's noisy", RED)]]),
    (7.0, 9.4, [[C("List pattern")], [C("(C# 11)", GREEN)]]),
    (9.4, 12.0, [[C("1", YELLOW), C(" = first item")], [C("..", YELLOW), C(" = anything")]]),
    (12.0, 14.4, [[C("var last", YELLOW)], [C("grabs the end")]]),
    (14.4, 16.4, [[C("Same result:")], [C("last = 9", GREEN)]]),
    (16.4, 19.0, [[C("It works for")], [C("any shape", GREEN)]]),
    (19.0, 21.6, [[C("Almost nobody")], [C("uses this yet", YELLOW)]]),
    (21.6, 99, [[C("...so stop writing")], [C("a[0] == 1 &&", RED)]]),
]
PREVIEW = [0, 3, 5.6, 8, 10.5, 15.2, 18.5, 22]
