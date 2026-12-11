var tasks = new List<Task>();

for (int i = 0; i < 3; i++)
    tasks.Add(Task.Run(() => Console.Write(i)));

Task.WaitAll(tasks.ToArray());
