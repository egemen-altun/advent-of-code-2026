import sys
from collections import deque

# read the wire list and build an undirected graph
fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
graph = {}
for line in open(fname).read().split("\n"):
    if not line.strip():
        continue
    a, rest = line.split("-")
    a = int(a)
    for b in map(int, rest.split(",")):
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)


def bfs(start):
    dist = {start: 0}
    q = deque([start])
    while q:
        x = q.popleft()
        for y in graph[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    return dist


# corners are the lights with only 2 wires
corners = [n for n in graph if len(graph[n]) == 2]
dists = [bfs(c) for c in corners]

# the middle light is equally far from all four corners
middle = [n for n in graph if len({d[n] for d in dists}) == 1]
print("part 1:", middle[0])
print("part 2: TODO")
