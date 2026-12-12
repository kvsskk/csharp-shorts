"""Short 10: loop to LINQ chain. Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE, CYAN

DURATION = 24.0
FONT = 44
EDITOR_ROWS = 7
TAG = "LINQ"

BEFORE = """var nums = new[] { 5, 8, 2, 9, 4 };
var res = new List<int>();
foreach (var n in nums)
    if (n % 2 == 0)
        res.Add(n * 10);
res.Sort();
Console.WriteLine(string.Join(",", res));"""
AFTER = """var nums = new[] { 5, 8, 2, 9, 4 };
var res = nums.Where(n => n % 2 == 0)
              .Select(n => n * 10)
              .Order();
Console.WriteLine(string.Join(",", res));"""

CODE = [
    {"t": 0, "code": BEFORE},
    {"t": 12.6, "t_end": 15.0, "code": AFTER},
    {"t": 21.6, "mode": "swap", "code": BEFORE},
]
HIGHLIGHT = [(2.4, 4.4, [3, 4, 5]), (17.6, 19.6, [1, 2, 3])]
RUNS = [
    {"t": 4.4, "t_end": 12.6, "out": [{"t": 5.0, "text": "20,40,80", "color": WHITE}]},
    {"t": 15.4, "t_end": 21.6, "out": [{"t": 16.0, "text": "20,40,80", "color": GREEN, "mark": "tick"}]},
]
PANELS = [{"t": 7.6, "t_end": 12.6, "title": "LINQ", "rows": [
    {"t": 0.0, "h": 74, "segs": [("Where  ", CYAN, 46), ("-> filter", WHITE, 46)]},
    {"t": 0.5, "h": 74, "segs": [("Select ", CYAN, 46), ("-> transform", WHITE, 46)]},
    {"t": 1.0, "h": 74, "segs": [("Order  ", CYAN, 46), ("-> sort", WHITE, 46)]},
]}]
CAPTIONS = [
    (0.0, 2.4, [[C("Turn this loop into")], [C("ONE statement", GREEN)]]),
    (2.4, 4.4, [[C("Filter. Transform.")], [C("Sort.", YELLOW)]]),
    (4.4, 5.0, [[C("It works...")]]),
    (5.0, 7.6, [[C("...but that's")], [C("a lot of noise", RED)]]),
    (7.6, 12.6, [[C("LINQ has a word")], [C("for each step", YELLOW)]]),
    (12.6, 15.4, [[C("Watch:")]]),
    (15.4, 17.6, [[C("Same output.")], [C("One chain", GREEN)]]),
    (17.6, 19.6, [[C("Reads like")], [C("plain English", GREEN)]]),
    (19.6, 21.6, [[C("Save this for your")], [C("next interview", YELLOW)]]),
    (21.6, 99, [[C("...so stop writing")], [C("loops like "), C("this", RED)]]),
]
PREVIEW = [0, 3, 6, 10, 14, 16.5, 18.5, 22]
