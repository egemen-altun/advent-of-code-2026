# Advent of Code 2026 - Day 3: Foggy Forest

with open("input.txt") as f:
    grid = f.read().split()


def find_trees(grid):
    return {(x, y) for y, line in enumerate(grid) for x, c in enumerate(line) if c == "#"}


def count_squares(grid):
    # positions of the trees in each row
    rows = [{x for x, c in enumerate(line) if c == "#"} for line in grid]
    total = 0
    for top in range(len(rows)):
        for bottom in range(top + 1, len(rows)):
            size = bottom - top
            # columns with a tree in both the top and bottom row
            both = rows[top] & rows[bottom]
            # a square needs two such columns exactly "size" apart
            total += sum(1 for x in both if x + size in both)
    return total


def count_rotated_squares(grid):
    trees = find_trees(grid)
    total = 0
    # treat every ordered pair of trees as one side of a square
    for ax, ay in trees:
        for bx, by in trees:
            dx, dy = bx - ax, by - ay
            if dx == 0 and dy == 0:
                continue
            # the other two corners: the side turned by 90 degrees
            if (bx - dy, by + dx) in trees and (ax - dy, ay + dx) in trees:
                total += 1
    # each square was found once for each of its 4 sides
    return total // 4


print("part 1:", count_squares(grid))
print("part 2:", count_rotated_squares(grid))
