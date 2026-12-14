"""Short 12: async void exceptions can't be caught. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE

DURATION = 26.0
FONT = 44
EDITOR_ROWS = 9
TAG = "async"

BEFORE = """try { Boom(); }
catch { Console.WriteLine("caught"); }
await Task.Delay(200);

async void Boom()
{
    await Task.Yield();
    throw new Exception("boom");
}"""
MID = BEFORE.replace("try { Boom(); }", "try { await Boom(); }")
AFTER = MID.replace("async void Boom()", "async Task Boom()")

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 13.0, "t_end": 13.6, "code": MID},
    {"t": 13.8, "t_end": 14.6, "code": AFTER},
    {"t": 23.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.6, [0, 1]), (8.0, 10.6, [4]), (15.0, 17.8, [0, 4])]
RUNS = [
    {"t": 4.6, "t_end": 13.0, "out": [
        {"t": 5.3, "text": "Unhandled exception.", "color": RED, "mark": "shake"},
        {"t": 5.6, "text": "System.Exception: boom", "color": RED}]},
    {"t": 15.0, "t_end": 23.6, "out": [{"t": 15.6, "text": "caught", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 8.0, "t_end": 13.0, "title": "WHY", "rows": [
    {"t": 0.0, "h": 62, "segs": [("async void returns", WHITE, 40)]},
    {"t": 0.3, "h": 70, "segs": [("nothing you can await", YELLOW, 40)]},
    {"t": 1.2, "h": 66, "segs": [("the error escapes", RED, 40)]},
    {"t": 2.0, "h": 70, "segs": [("-> app crashes", RED, 46)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("This try/catch")], [C("catches NOTHING", RED)]]),
    (2.4, 4.6, [[C("Boom() throws.")], [C("We catch it... right?")]]),
    (4.6, 5.3, [[C("Run it")]]),
    (5.3, 8.0, [[C("The whole app")], [C("CRASHED", RED)]]),
    (8.0, 10.6, [[C("async void", RED)], [C("has no Task to watch")]]),
    (10.6, 13.0, [[C("The exception flies")], [C("past your catch", YELLOW)]]),
    (13.0, 15.0, [[C("The fix: ", GREEN), C("async Task")], [C("+ await")]]),
    (15.0, 17.8, [[C("Now it's")], [C("caught", GREEN)]]),
    (17.8, 20.6, [[C("Use async void")], [C("ONLY for event handlers", YELLOW)]]),
    (20.6, 23.6, [[C("This bug kills")], [C("production apps", RED)]]),
    (23.6, 99, [[C("...that's why this")], [C("catches NOTHING", RED)]]),
]
PREVIEW = [0, 3, 6, 9, 14, 16, 19, 24]
