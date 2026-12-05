from math import sin

with open("E:\Download\НТО\python3_course\data2.txt", "r") as f:
    lines = f.readlines()
    lines = lines[1:len(lines)]

    for i in lines:
        x, sin_x = i.split()
        
        x = float(x.strip())
        sin_x = float(sin_x.strip())

        act_sin = sin(x)

        if sin_x == act_sin:
            print("YEAY!")
        else:
            print("BOO!")