# Advent of Code 2026 - Day 10: Icy Expanse
from collections import deque
from math import prod


def distances(grid, start):
    # BFS from start, crystals (#) are walls
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[nr, nc] = dist[r, c] + 1
                queue.append((nr, nc))
    return dist


def hungarian(cost):
    # minimum cost assignment of n robots to n shelters
    n = len(cost)
    u, v = [0] * (n + 1), [0] * (n + 1)
    match, way = [0] * (n + 1), [0] * (n + 1)
    for i in range(1, n + 1):
        match[0] = i
        j0 = 0
        low = [float("inf")] * (n + 1)
        used = [False] * (n + 1)
        while match[j0]:
            used[j0] = True
            i0, delta = match[j0], float("inf")
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < low[j]:
                        low[j], way[j] = cur, j0
                    if low[j] < delta:
                        delta, j1 = low[j], j
            for j in range(n + 1):
                if used[j]:
                    u[match[j]] += delta
                    v[j] -= delta
                else:
                    low[j] -= delta
            j0 = j1
        while j0:
            match[j0] = match[way[j0]]
            j0 = way[j0]
    return sum(cost[match[j] - 1][j - 1] for j in range(1, n + 1))


def find(grid, char):
    return [(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == char]


def fewest_moves(grid):
    # robots are interchangeable: if one blocks another, they can swap targets,
    # so the answer is the cheapest robot -> shelter matching
    shelters = find(grid, "S")
    cost = []
    for robot in find(grid, "@"):
        dist = distances(grid, robot)
        cost.append([dist.get(s, 10**9) for s in shelters])
    return hungarian(cost)


def broadcast_moves(grid):
    # every robot lives in its own walled-off area (one shelter each), so they
    # never collide. Number the open cells and A* over all robot positions.
    cells = [p for p in find(grid, ".") + find(grid, "@") + find(grid, "S")]
    ids = {p: i for i, p in enumerate(cells)}
    robots = [ids[p] for p in find(grid, "@")]
    shelters = [ids[p] for p in find(grid, "S")]
    # step[d][cell] = cell after moving in direction d (stays if blocked)
    step = [[ids.get((r + dr, c + dc), ids[r, c]) for r, c in cells]
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))]

    # heuristic: the robot farthest from its shelter needs at least that many moves
    h = [0] * len(cells)
    for s in shelters:
        for p, d in distances(grid, cells[s]).items():
            h[ids[p]] = d

    start = tuple(robots)
    best = {start: 0}
    buckets = {max(h[i] for i in start): [(0, start)]}
    f = min(buckets)
    while buckets:
        stack = buckets.get(f)
        if not stack:
            buckets.pop(f, None)
            f += 1
            continue
        g, state = stack.pop()
        if g > best[state]:
            continue
        if f == g:  # heuristic is 0: everyone is in a shelter
            return g
        for move in step:
            new = tuple(map(move.__getitem__, state))
            if g + 1 < best.get(new, 1 << 30):
                best[new] = g + 1
                nf = g + 1 + max(map(h.__getitem__, new))
                buckets.setdefault(nf, []).append((g + 1, new))


def part1(text):
    return prod(fewest_moves(region.split("\n")) for region in text.split("\n\n"))


def part2(text):
    return prod(broadcast_moves(region.split("\n")) for region in text.split("\n\n"))


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read().strip()
    print("part 1:", part1(data))
    print("part 2:", part2(data))
