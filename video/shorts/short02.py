"""Short 2: Delete a whole class with ONE C# feature (record). Outputs verified with .NET 8."""
from shortgen import C, GREEN, RED, YELLOW, WHITE

DURATION = 24.0
FONT = 40
EDITOR_ROWS = 9
TAG = "Records"

CLASS = """public class User
{
  public string Name { get; }
  public int Age { get; }
  public User(string n, int a)
  { Name = n; Age = a; }
  public override bool
    Equals(object o) =>
    o is User u && u.Name ==
    Name && u.Age == Age;
  public override int
    GetHashCode() =>
    HashCode.Combine(Name, Age);
  public override string
    ToString() =>
    $"User {{ Name = {Name}, " +
    $"Age = {Age} }}";
}"""
USAGE = """var u1 = new User("Ana", 25);
var u2 = new User("Ana", 25);
Console.WriteLine(u1 == u2);
Console.WriteLine(u1);

"""
RECORD = USAGE + "record User(string Name, int Age);"

CODE = [
    {"t": 0, "code": CLASS, "font": 20},
    {"t": 5.0, "t_end": 5.8, "mode": "wipe", "code": USAGE},
    {"t": 6.0, "t_end": 7.4, "code": RECORD},
    {"t": 21.6, "mode": "swap", "code": CLASS, "font": 20},
]
HIGHLIGHT = [(8.6, 11.4, [2]), (11.4, 14.2, [3]), (14.2, 19.2, [5])]
RUNS = [{"t": 7.8, "t_end": 21.6, "out": [
    {"t": 8.5, "text": "True", "color": GREEN, "mark": "tick"},
    {"t": 8.8, "text": "User { Name = Ana, Age = 25 }", "color": GREEN, "mark": "tick"},
]}]
CAPTIONS = [
    (0.0, 2.5, [[C("Watch me delete")], [C("this whole class")]]),
    (2.5, 5.0, [[C("Constructor. Equals.")], [C("GetHashCode. ToString.", YELLOW)]]),
    (5.0, 6.0, [[C("Gone.", RED)]]),
    (6.0, 7.8, [[C("Replaced by")], [C("ONE line", GREEN)]]),
    (7.8, 8.6, [[C("Does it still work?")]]),
    (8.6, 11.4, [[C("Value equality:")], [C("True", GREEN)]]),
    (11.4, 14.2, [[C("ToString()")], [C("for free", GREEN)]]),
    (14.2, 17.0, [[C("And it's "), C("immutable", YELLOW)]]),
    (17.0, 19.2, [[C("record = data class")], [C("in 1 line", GREEN)]]),
    (19.2, 21.6, [[C("Save this for your")], [C("next interview", YELLOW)]]),
    (21.6, 99, [[C("So stop writing")], [C("this whole class", RED)]]),
]
PREVIEW = [0, 3, 5.4, 6.8, 9.5, 12, 15, 22]
