from math import exp

m = int(input())

results = []
x = 0.0
for i in range(m):
    k, t = (float(x) for x in input().split())
    x = 1 - (1 - x) * exp(-t*t)
    results.append(x)

print(" ".join(f"{x:.6f}" for x in results))