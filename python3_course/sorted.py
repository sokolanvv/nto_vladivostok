with open("E:\Download\НТО\python3_course\data1.txt", "r") as f:
    lines = f.readlines()

    for i in lines:
        i = float(i.strip())

    unsorted_lines = lines
    sorted_lines = sorted(unsorted_lines)

    for i in range(len(lines)):
        print(f"{unsorted_lines[i]} ---- {sorted_lines[i]}\n")