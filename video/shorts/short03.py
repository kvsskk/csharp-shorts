"""Short 3: the Task.Run loop that prints 333. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, CYAN, BLUE

DURATION = 28.0
FONT = 46
EDITOR_ROWS = 7
TAG = "Interview Q"

BEFORE = """var tasks = new List<Task>();
for (int i = 0; i < 3; i++) {
    tasks.Add(Task.Run(() =>
        Console.Write(i)));
}
Task.WaitAll(tasks.ToArray());"""
MID = BEFORE.replace("i++) {\n", "i++) {\n    int copy = i;\n")
AFTER = MID.replace("Console.Write(i)", "Console.Write(copy)")
ORDERED = """for (int i = 0; i < 3; i++)
    await Task.Run(() =>
        Console.Write(i));"""

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 14.0, "t_end": 14.9, "code": MID},
    {"t": 15.1, "t_end": 15.8, "code": AFTER},
    {"t": 20.4, "mode": "swap", "code": ORDERED},
    {"t": 25.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(7.8, 13.8, [3]), (15.0, 17.0, [2, 4]), (22.0, 23.6, [1])]
RUNS = [
    {"t": 4.8, "t_end": 13.8, "out": [{"t": 5.5, "text": "333", "color": RED, "mark": "shake"}]},
    {"t": 17.0, "t_end": 20.4, "out": [{"t": 17.6, "text": "021", "color": GREEN, "mark": "tick"}]},
    {"t": 21.2, "t_end": 25.6, "out": [{"t": 21.8, "text": "012", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.8, "t_end": 13.8, "title": "WHAT HAPPENS", "rows": [
    {"t": 0.0, "h": 62, "segs": [("task 0 -> ", WHITE, 40), ("Write(i)", CYAN, 40)]},
    {"t": 0.3, "h": 62, "segs": [("task 1 -> ", WHITE, 40), ("Write(i)", CYAN, 40)]},
    {"t": 0.6, "h": 80, "segs": [("task 2 -> ", WHITE, 40), ("Write(i)", CYAN, 40)]},
    {"t": 3.0, "h": 80, "segs": [("they run later: ", YELLOW, 40), ("i = 3", RED, 48)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("Senior devs fail this.")], [C("Guess the output", YELLOW)]]),
    (2.4, 3.2, [[C("3", YELLOW)]], "big"),
    (3.2, 4.0, [[C("2", YELLOW)]], "big"),
    (4.0, 4.8, [[C("1", YELLOW)]], "big"),
    (4.8, 5.5, [[C("Running...")]]),
    (5.5, 7.8, [[C("333", RED), C("?!")], [C("Not 012?")]]),
    (7.8, 10.8, [[C("All 3 lambdas share")], [C("the SAME i", YELLOW)]]),
    (10.8, 13.8, [[C("They run after the loop:")], [C("i is already 3", RED)]]),
    (13.8, 15.0, [[C("The fix:", GREEN)]]),
    (15.0, 17.0, [[C("Copy i inside")], [C("the loop", GREEN)]]),
    (17.0, 18.8, [[C("Each task gets")], [C("its own copy", GREEN)]]),
    (18.8, 20.4, [[C("Order? "), C("Random.", YELLOW)]]),
    (20.4, 22.0, [[C("Need 0, 1, 2")], [C("in order?", YELLOW)]]),
    (22.0, 23.6, [[C("await", BLUE), C(" each one")]]),
    (23.6, 25.6, [[C("Comment your answer")], [C("BEFORE the reveal", YELLOW)]]),
    (25.6, 99, [[C("...so what does")], [C("this print?", YELLOW)]]),
]
PREVIEW = [0, 3.5, 6, 11, 15.5, 18, 22.5, 26]
