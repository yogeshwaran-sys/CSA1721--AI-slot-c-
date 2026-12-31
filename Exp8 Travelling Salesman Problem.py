import itertools

cities = ['A', 'B', 'C', 'D']

cost = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
best = 999
for p in itertools.permutations([1, 2, 3]):
    path = [0] + list(p) + [0]
    total = sum(cost[path[i]][path[i+1]] for i in range(4))
    if total < best:
        best = total
        route = path

print("Shortest Path:", [cities[i] for i in route])
print("Minimum Cost:", best)
