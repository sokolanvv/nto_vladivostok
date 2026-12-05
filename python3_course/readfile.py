with open("E:\Download\НТО\python3_course\data0.txt", "r") as f:
    strings = f.read()

    strings = strings.split()

    acc = 0
    for i in strings:
        acc += int(i)
    avg = acc / len(strings)

    print(f"Среднее арифметическое: {avg}")