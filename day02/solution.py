from collections import Counter

COLORS = "roygbv"
prog = open("input.txt").read().strip()


def dist(pos, target):
    # distance to the next waypoint of the target color (a full lap if same color)
    return (target - pos) % 6 or 6


# part 1: follow the program as written
pos = 0
total = 0
for ch in prog:
    t = COLORS.index(ch)
    total += dist(pos, t)
    pos = t
print("part 1:", total)

# part 2: rearrange so every instruction moves as far as possible (greedy)
left = Counter(prog)
pos = 0
total = 0
for _ in range(len(prog)):
    best = max((k for k in range(6) if left[COLORS[k]] > 0), key=lambda k: dist(pos, k))
    total += dist(pos, best)
    left[COLORS[best]] -= 1
    pos = best
print("part 2:", total)
