var u1 = new User("Ana", 25);
var u2 = new User("Ana", 25);
Console.WriteLine(u1.Equals(u2));
Console.WriteLine(u1);

public class User
{
    public string Name { get; }
    public int Age { get; }

    public User(string name, int age)
    {
        Name = name;
        Age = age;
    }

    public override bool Equals(object obj) =>
        obj is User u && u.Name == Name && u.Age == Age;

    public override int GetHashCode() => HashCode.Combine(Name, Age);

    public override string ToString() =>
        $"User {{ Name = {Name}, Age = {Age} }}";
}
