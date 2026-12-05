from math import cos

with open("E:\Download\НТО\python3_course\\new_data.txt", "w", encoding="utf-8") as f:
    lines = []

    lines.append("# x cos(x)\n")

    for i in range(100):
        lines.append(str(i) + " " + str(cos(i)) + "\n")
    
    f.writelines(lines)