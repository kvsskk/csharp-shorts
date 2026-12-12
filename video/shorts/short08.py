"""Short 8: switch statement to switch expression. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE

DURATION = 24.0
FONT = 40
EDITOR_ROWS = 8
TAG = "Switch"

HEAD = "Console.WriteLine(Size(42));\n\n"
BEFORE = HEAD + """string Size(int n)
{
    switch (n)
    {
        case < 10: return "small";
        case < 100: return "medium";
        default: return "large";
    }
}"""
AFTER = HEAD + """string Size(int n) => n switch
{
    < 10 => "small",
    < 100 => "medium",
    _ => "large"
};"""

CODE = [
    {"t": 0, "code": BEFORE, "font": 28},
    {"t": 5.0, "t_end": 5.8, "mode": "wipe", "code": HEAD},
    {"t": 6.0, "t_end": 8.4, "code": AFTER},
    {"t": 21.6, "mode": "swap", "code": BEFORE, "font": 28},
]
HIGHLIGHT = [(12.0, 14.6, [4, 5]), (14.6, 17.2, [6]), (17.2, 19.4, [2])]
RUNS = [{"t": 8.8, "t_end": 21.6, "out": [{"t": 9.4, "text": "medium", "color": GREEN, "mark": "tick"}]}]
CAPTIONS = [
    (0.0, 2.5, [[C("This switch is")], [C("11 lines", RED), C(" long")]]),
    (2.5, 5.0, [[C("case... return...")], [C("default... braces...", YELLOW)]]),
    (5.0, 6.0, [[C("Delete it.", RED)]]),
    (6.0, 8.8, [[C("Switch")], [C("expression", GREEN)]]),
    (8.8, 9.4, [[C("Same result?")]]),
    (9.4, 12.0, [[C("Same result:")], [C("medium", GREEN)]]),
    (12.0, 14.6, [[C("Arrows", YELLOW), C(" instead of")], [C("case + return")]]),
    (14.6, 17.2, [[C("_", YELLOW), C(" is the default")]]),
    (17.2, 19.4, [[C("It returns a value")], [C("directly", GREEN)]]),
    (19.4, 21.6, [[C("Save this for your")], [C("next interview", YELLOW)]]),
    (21.6, 99, [[C("...so why still write")], [C("11 lines?", RED)]]),
]
PREVIEW = [0, 3, 5.4, 7.2, 10, 13, 15, 22]
