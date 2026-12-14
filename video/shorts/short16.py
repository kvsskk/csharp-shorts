"""Short 16: Substring vs AsSpan, 32,000 bytes vs 0. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE

DURATION = 25.0
FONT = 40
EDITOR_ROWS = 10
TAG = "Span<T>"

BEFORE = """string d = "2026-12-14";
int.Parse("1"); // warm-up
long m = Mem();
for (int i = 0; i < 1000; i++)
    int.Parse(d.Substring(0, 4));
long used = Mem() - m;
Console.WriteLine($"{used} bytes");

long Mem() =>
    GC.GetAllocatedBytesForCurrentThread();"""
AFTER = BEFORE.replace("d.Substring(0, 4)", "d.AsSpan(0, 4)")

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 13.2, "t_end": 14.2, "code": AFTER},
    {"t": 22.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [3, 4]), (7.6, 13.2, [4]), (17.2, 19.8, [4])]
RUNS = [
    {"t": 4.4, "t_end": 13.2, "out": [{"t": 5.0, "text": "32000 bytes", "color": RED, "mark": "shake"}]},
    {"t": 14.6, "t_end": 22.6, "out": [{"t": 15.2, "text": "0 bytes", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.6, "t_end": 13.2, "title": "MEMORY", "rows": [
    {"t": 0.0, "h": 56, "segs": [("Substring -> new string", WHITE, 36)]},
    {"t": 0.5, "h": 56, "segs": [("x 1000 = 1000 strings", RED, 36)]},
    {"t": 1.2, "h": 56, "segs": [("the GC has to clean up", YELLOW, 36)]},
    {"t": 2.6, "h": 56, "segs": [("Span = a window, no copy", GREEN, 36)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("Same code.")], [C("32,000 bytes", RED), C(" vs "), C("0", GREEN)]]),
    (2.4, 4.4, [[C("Parse the year")], [C("1000 times", YELLOW)]]),
    (4.4, 5.0, [[C("Run it")]]),
    (5.0, 7.6, [[C("32,000 bytes", RED)], [C("of garbage")]]),
    (7.6, 10.4, [[C("Substring makes")], [C("a NEW string", YELLOW), C(" every time")]]),
    (10.4, 13.2, [[C("More work for")], [C("the garbage collector", RED)]]),
    (13.2, 14.6, [[C("The fix: ", GREEN), C("AsSpan")]]),
    (14.6, 17.2, [[C("0 bytes", GREEN)], [C("allocated")]]),
    (17.2, 19.8, [[C("Span points INTO")], [C("the original string", GREEN)]]),
    (19.8, 22.6, [[C("This is how .NET")], [C("got so fast", YELLOW)]]),
    (22.6, 99, [[C("...that's why it cost")], [C("32,000 bytes", RED)]]),
]
PREVIEW = [0, 3, 6, 10, 13.8, 16, 18.5, 23]
