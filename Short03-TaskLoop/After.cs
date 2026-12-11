var tasks = new List<Task>();

for (int i = 0; i < 3; i++)
{
    int copy = i;
    tasks.Add(Task.Run(() => Console.Write(copy)));
}

Task.WaitAll(tasks.ToArray());
