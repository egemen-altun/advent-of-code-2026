# Day 8: Word Pass
from math import isqrt


def letter(seed, i):
    # follow position i (0-based) back until it lands inside the seed
    size = len(seed)
    while i >= size:
        # step n added the positions size + n(n-1)/2 up to size + n(n+1)/2 - 1
        n = (isqrt(8 * (i - size) + 1) + 1) // 2
        k = i - size - n * (n - 1) // 2
        # it is a reversed copy of the n letters starting at the nth letter
        i = 2 * n - 2 - k
    return seed[i]


def password(seed, start, length):
    return "".join(letter(seed, i) for i in range(start - 1, start - 1 + length))


with open("input.txt") as f:
    seed, start, length = [line.split(": ")[1].strip() for line in f]

print("part 1:", password(seed, int(start), int(length)))
print("part 2:", password(seed, int(start) + 100000000000000, int(length)))
