
from collections import deque

def bfs():
    start = (3, 3, 0)
    goal = (0, 0, 1)

    moves = [(2,0), (0,2), (1,1), (1,0), (0,1)]

    queue = deque([(start, [])])
    visited = set()

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path + [state]

        if state in visited:
            continue

        visited.add(state)
        m, c, boat = state

        for dm, dc in moves:
            if boat == 0:
                new = (m-dm, c-dc, 1)
            else:
                new = (m+dm, c+dc, 0)

            ml, cl, _ = new
            mr, cr = 3-ml, 3-cl

            if (0 <= ml <= 3 and 0 <= cl <= 3
                and (ml == 0 or ml >= cl)
                and (mr == 0 or mr >= cr)):
                queue.append((new, path + [state]))

print("Missionaries and Cannibals Solution:")
solution = bfs()

for step in solution:
    print(step)
