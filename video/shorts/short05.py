"""Short 5: int.MaxValue + 1 goes negative. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, CYAN, BLUE

DURATION = 24.0
FONT = 46
EDITOR_ROWS = 4
TAG = "Overflow"

BEFORE = """int max = int.MaxValue;
Console.WriteLine(max);
Console.WriteLine(max + 1);"""
AFTER = BEFORE.replace("(max + 1)", "((long)max + 1)")

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 12.8, "t_end": 13.6, "code": AFTER},
    {"t": 21.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [2]), (14.6, 17.4, [2])]
RUNS = [
    {"t": 4.4, "t_end": 12.6, "out": [
        {"t": 5.1, "text": "2147483647", "color": WHITE},
        {"t": 5.5, "text": "-2147483648", "color": RED, "mark": "shake"}]},
    {"t": 14.6, "t_end": 21.6, "out": [
        {"t": 15.2, "text": "2147483647", "color": WHITE},
        {"t": 15.5, "text": "2147483648", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.6, "t_end": 12.6, "title": "INSIDE AN INT (32 BITS)", "rows": [
    {"t": 0.0, "h": 66, "segs": [("  0111...1111", CYAN, 48)]},
    {"t": 0.5, "h": 66, "segs": [("+ 0000...0001", WHITE, 48)]},
    {"t": 1.0, "h": 80, "segs": [("= 1000...0000", RED, 48)]},
    {"t": 1.8, "h": 70, "segs": [("first bit = sign -> negative", YELLOW, 36)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("Add 1. Get a")], [C("NEGATIVE", RED), C(" number")]]),
    (2.4, 4.4, [[C("The biggest int")], [C("plus 1 = ?", YELLOW)]]),
    (4.4, 5.5, [[C("Let's see...")]]),
    (5.5, 7.6, [[C("NEGATIVE", RED), C("?!")]]),
    (7.6, 10.2, [[C("int has 32 bits.")], [C("It ", WHITE), C("overflows", RED)]]),
    (10.2, 12.6, [[C("and wraps around")], [C("silently", YELLOW)]]),
    (12.6, 14.6, [[C("The fix: ", GREEN), C("long")]]),
    (14.6, 17.4, [[C("long has 64 bits")], [C("plenty of room", GREEN)]]),
    (17.4, 19.6, [[C("Or use "), C("checked()", BLUE)], [C("to throw an error")]]),
    (19.6, 21.6, [[C("Save this for your")], [C("next interview", YELLOW)]]),
    (21.6, 99, [[C("...and that's how +1")], [C("went negative", RED)]]),
]
PREVIEW = [0, 3, 6, 10, 13.2, 16, 18, 22]
