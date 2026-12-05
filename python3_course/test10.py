k = int(input())
x = input().split()
f = input().split()

result = []

for i in range(len(f)):
    if int(f[i]) == 0:
        result.append(float(x[i]))

if len(result) < k:
    print("NO DATA")
else:
    acc = 0.0
    for i in result:
        acc += i
    print(acc)