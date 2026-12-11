# Day 11: Sprawling Warehouse


def parse(text):
    # each line -> (flip, x, op, y); op and y are None without a condition
    program = []
    for line in text.strip().splitlines():
        expr, _, cond = line.partition(" if ")
        parts = expr.split()[2:]
        if parts[0] == "acc":  # acc + X
            flip, x = False, int(parts[2])
        else:  # X - acc
            flip, x = True, int(parts[0])
        op, y = None, None
        if cond:
            _, op, y = cond.split()
            y = int(y)
        program.append((flip, x, op, y))
    return program


def run(program, acc):
    for flip, x, op, y in program:
        if (op == "<" and acc >= y) or (op == ">" and acc <= y):
            continue
        acc = x - acc if flip else acc + x
    return acc


def clip(intervals, lo, hi):
    out = [(max(a, lo), min(b, hi)) for a, b in intervals]
    return [(a, b) for a, b in out if a <= b]


def merge(intervals):
    out = []
    for a, b in sorted(intervals):
        if out and a <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def preimages(program, item):
    # walk backwards, keeping every value that still ends at item (as intervals)
    inf = float("inf")
    found = [(item, item)]
    for flip, x, op, y in reversed(program):
        if flip:  # inverse of x - acc is x - result
            back = [(x - b, x - a) for a, b in found]
        else:
            back = [(a - x, b - x) for a, b in found]
        if op is None:
            found = merge(back)
        elif op == "<":  # runs below y, skipped from y up
            found = merge(clip(back, -inf, y - 1) + clip(found, y, inf))
        else:  # runs above y, skipped up to y
            found = merge(clip(back, y + 1, inf) + clip(found, -inf, y))
    return found


def count(intervals):
    return sum(b - a + 1 for a, b in intervals)


if __name__ == "__main__":
    with open("input.txt") as f:
        program = parse(f.read())
    print("part 1:", run(program, 2026))
    print("part 2:", count(preimages(program, 2026)))
