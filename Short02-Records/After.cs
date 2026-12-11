var u1 = new User("Ana", 25);
var u2 = new User("Ana", 25);
Console.WriteLine(u1.Equals(u2));
Console.WriteLine(u1);

public record User(string Name, int Age);
