import re

buttons = re.findall(r"\[(.*?)\]", open("input.txt").read())

def press(n, b):
    # apply one button to the number on the screen
    if b == "oct":
        return int(format(n, "o"))
    if b == "bksp":
        return n // 10
    if "->" in b:
        a, c = b.split("->")
        return int(str(n).replace(a, c))
    if b[0] == "*":
        return n * int(b[1:])
    if b[0] == "/":
        return n // int(b[1:])
    return int(str(n) + b)  # int() drops the leading 0

def reachable(presses=None, limit=None):
    # BFS over screen values; presses=None means keep going until nothing new
    seen = {0}
    frontier = {0}
    done = 0
    while frontier and done != presses:
        new = {press(n, b) for n in frontier for b in buttons}
        if limit is not None:
            new = {n for n in new if n <= limit}  # too long: button does nothing
        frontier = new - seen
        seen |= frontier
        done += 1
    return seen

print("part 1:", sum(reachable(3)))

# part 2: any number of presses, screen holds at most four digits
print("part 2:", sum(reachable(limit=9999)))
