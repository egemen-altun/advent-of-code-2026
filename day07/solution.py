# Day 7: Lava Flows
import re

def solve(text):
    rules = {}  # name -> list of rules (some names are defined many times)
    for line in text.strip().splitlines():
        m = re.match(r"(\w+) is at (-?\d+),(-?\d+)$", line)
        if m:
            rules.setdefault(m[1], []).append(("at", int(m[2]), int(m[3])))
            continue
        m = re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$", line)
        if m:
            rules.setdefault(m[1], []).append(("off", int(m[2]), int(m[3]), m[4]))
            continue
        m = re.match(r"(\w+) is between (\w+) and (\w+)$", line)
        if m:
            rules.setdefault(m[1], []).append(("mid", m[2], m[3]))

    pos = {}
    # keep resolving until nothing new is found
    changed = True
    while changed:
        changed = False
        for name, rs in rules.items():
            if name in pos:
                continue
            for r in rs:
                if r[0] == "at":
                    pos[name] = (r[1], r[2])
                elif r[0] == "off" and r[3] in pos:
                    x, y = pos[r[3]]
                    pos[name] = (x + r[1], y + r[2])
                elif r[0] == "mid" and r[1] in pos and r[2] in pos:
                    a, b = pos[r[1]], pos[r[2]]
                    pos[name] = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
                if name in pos:
                    changed = True
                    break
    return pos.get("SHOVEL")

if __name__ == "__main__":
    print("part 1:", "%d,%d" % solve(open("input.txt").read()))
