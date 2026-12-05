with open("E:\Download\НТО\python3_course\data1.txt", "r") as f:
    lines = f.readlines()

    for i in lines:

        i = int(float(i.strip()))

        # i = i.strip()
        # i = float(i)
        # i = int(i)

        print(i)