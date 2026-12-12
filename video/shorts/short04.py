"""Short 4: 0.1 + 0.2 == 0.3 is False. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, CYAN

DURATION = 24.0
FONT = 46
EDITOR_ROWS = 4
TAG = "double vs decimal"

BEFORE = """double x = 0.1 + 0.2;
Console.WriteLine(x == 0.3);
Console.WriteLine(x);"""
AFTER = """decimal x = 0.1m + 0.2m;
Console.WriteLine(x == 0.3m);
Console.WriteLine(x);"""

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 12.8, "t_end": 14.5, "code": AFTER},
    {"t": 21.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [0, 1]), (14.8, 17.6, [0])]
RUNS = [
    {"t": 4.4, "t_end": 12.6, "out": [
        {"t": 5.1, "text": "False", "color": RED, "mark": "shake"},
        {"t": 5.5, "text": "0.30000000000000004", "color": RED}]},
    {"t": 14.8, "t_end": 21.6, "out": [
        {"t": 15.4, "text": "True", "color": GREEN, "mark": "tick"},
        {"t": 15.7, "text": "0.3", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.6, "t_end": 12.6, "title": "INSIDE A DOUBLE", "rows": [
    {"t": 0.0, "h": 62, "segs": [("0.1 in binary:", WHITE, 40)]},
    {"t": 0.4, "h": 80, "segs": [("0.000110011001100...", CYAN, 44)]},
    {"t": 1.2, "h": 70, "segs": [("never ends -> rounded", YELLOW, 40)]},
    {"t": 2.6, "h": 70, "segs": [("tiny errors add up", RED, 40)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("Is math broken")], [C("in C#?", YELLOW)]]),
    (2.4, 4.4, [[C("0.1 + 0.2 == 0.3", CYAN)], [C("...right?")]]),
    (4.4, 5.1, [[C("Let's run it")]]),
    (5.1, 7.6, [[C("False", RED), C("?!")], [C("It's 0.30000000000000004")]]),
    (7.6, 10.2, [[C("double stores numbers")], [C("in binary", YELLOW)]]),
    (10.2, 12.6, [[C("0.1 can't be stored")], [C("exactly", RED)]]),
    (12.6, 14.8, [[C("The fix: ", GREEN), C("decimal")]]),
    (14.8, 17.6, [[C("decimal is base 10")], [C("so 0.1 is exact", GREEN)]]),
    (17.6, 19.6, [[C("Use it for")], [C("money", YELLOW)]]),
    (19.6, 21.6, [[C("Save this for your")], [C("next interview", YELLOW)]]),
    (21.6, 99, [[C("...so never use ==")], [C("with double", RED)]]),
]
PREVIEW = [0, 3, 6, 10, 13.6, 16, 18, 22]
