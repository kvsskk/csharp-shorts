"""Short 6: "5" + 3 vs 5 + 3 vs '5' + 3. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, CYAN, ORANGE

DURATION = 27.0
FONT = 46
EDITOR_ROWS = 4
TAG = "Quiz"

BEFORE = """Console.WriteLine("5" + 3);
Console.WriteLine(5 + 3);
Console.WriteLine('5' + 3);"""
AFTER = BEFORE.replace("('5' + 3)", "(('5' - '0') + 3)")

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 17.2, "t_end": 18.4, "code": AFTER},
    {"t": 24.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(5.4, 7.8, [0]), (7.8, 10.2, [1]), (10.2, 12.4, [2]), (19.0, 21.4, [2])]
RUNS = [
    {"t": 4.8, "t_end": 12.4, "out": [
        {"t": 5.4, "text": "53", "color": WHITE},
        {"t": 7.8, "text": "8", "color": WHITE},
        {"t": 10.2, "text": "56", "color": RED, "mark": "shake"}]},
    {"t": 18.8, "t_end": 24.6, "out": [
        {"t": 19.3, "text": "53", "color": WHITE},
        {"t": 19.5, "text": "8", "color": WHITE},
        {"t": 19.7, "text": "8", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 12.4, "t_end": 17.0, "title": "CHARS ARE NUMBERS", "rows": [
    {"t": 0.0, "h": 60, "segs": [("'0' = 48", CYAN, 40)]},
    {"t": 0.2, "h": 60, "segs": [("'1' = 49   ...", CYAN, 40)]},
    {"t": 0.5, "h": 74, "segs": [("'5' = 53", YELLOW, 50)]},
    {"t": 2.4, "h": 74, "segs": [("53 + 3 = 56", RED, 50)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("3 lines.")], [C("3 different answers", YELLOW)]]),
    (2.4, 3.2, [[C("3", YELLOW)]], "big"),
    (3.2, 4.0, [[C("2", YELLOW)]], "big"),
    (4.0, 4.8, [[C("1", YELLOW)]], "big"),
    (4.8, 5.4, [[C("Line 1...")]]),
    (5.4, 7.8, [[C("string + int =")], [C('text: "53"', ORANGE)]]),
    (7.8, 10.2, [[C("int + int =")], [C("math: 8", GREEN)]]),
    (10.2, 12.4, [[C("char + int =")], [C("56", RED), C("?!")]]),
    (12.4, 14.8, [[C("A char is a number:")], [C("its character code", YELLOW)]]),
    (14.8, 17.0, [[C("'5'", ORANGE), C(" is 53.")], [C("53 + 3 = "), C("56", RED)]]),
    (17.0, 19.0, [[C("Want the digit?")], [C("Subtract "), C("'0'", ORANGE)]]),
    (19.0, 21.4, [[C("'5' - '0'", ORANGE), C(" = 5")], [C("5 + 3 = "), C("8", GREEN)]]),
    (21.4, 24.6, [[C("Comment your score:")], [C("0, 1, 2 or 3?", YELLOW)]]),
    (24.6, 99, [[C("...did you")], [C("get all 3?", YELLOW)]]),
]
PREVIEW = [0, 3, 6, 11, 14, 16, 20, 25]
