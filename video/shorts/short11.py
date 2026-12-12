"""Short 11: file-scoped namespaces. Both versions verified to build with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE

DURATION = 24.0
FONT = 46
EDITOR_ROWS = 7
TAG = "C# 10"

BEFORE = """namespace Shop.Orders
{
    public class Order
    {
        public int Id { get; set; }
    }
}"""
AFTER = """namespace Shop.Orders;

public class Order
{
    public int Id { get; set; }
}"""

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 6.4, "t_end": 7.1, "mode": "wipe", "code": ""},
    {"t": 7.2, "t_end": 9.6, "code": AFTER},
    {"t": 21.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [0, 1, 6]), (9.8, 12.2, [0])]
RUNS = [{"t": 12.2, "t_end": 21.6, "cmd": "dotnet build", "out": [
    {"t": 12.9, "text": "Build succeeded", "color": GREEN, "mark": "tick"},
    {"t": 13.2, "text": "0 Error(s)", "color": GREEN}]}]
CAPTIONS = [
    (0.0, 2.4, [[C("Your C# files have")], [C("wasted space", RED)]]),
    (2.4, 4.4, [[C("Everything is pushed")], [C("right by "), C("namespace { }", YELLOW)]]),
    (4.4, 6.4, [[C("Watch this.")]]),
    (6.4, 7.2, [[C("Delete.", RED)]]),
    (7.2, 9.8, [[C("File-scoped")], [C("namespace", GREEN)]]),
    (9.8, 12.2, [[C("Just end it with")], [C("a semicolon ;", YELLOW)]]),
    (12.2, 14.8, [[C("Same code.")], [C("Builds fine", GREEN)]]),
    (14.8, 17.2, [[C("One less indent")], [C("in EVERY file", GREEN)]]),
    (17.2, 19.4, [[C("Works in")], [C("C# 10 and newer", YELLOW)]]),
    (19.4, 21.6, [[C("Save this for your")], [C("next code review", YELLOW)]]),
    (21.6, 99, [[C("...stop wasting")], [C("your "), C("indentation", RED)]]),
]
PREVIEW = [0, 3, 6.8, 8.5, 11, 13.5, 16, 22]
