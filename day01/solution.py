from collections import Counter

ids = open("input.txt").read().split()
counts = Counter(ids)

# part 1: multiply the three most common IDs
top = [k for k, _ in counts.most_common(3)]
p1 = 1
for k in top:
    p1 *= int(k)
print("part 1:", p1)

# part 2: multiply the three least common IDs
bottom = [k for k, _ in sorted(counts.items(), key=lambda kv: kv[1])[:3]]
p2 = 1
for k in bottom:
    p2 *= int(k)
print("part 2:", p2)
