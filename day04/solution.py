codes = open("input.txt").read().split()

def shortest(code):
    # smallest period where every position that repeats agrees (? matches anything)
    for n in range(1, len(code) + 1):
        if all(len(set(code[i::n]) - {"?"}) <= 1 for i in range(n)):
            return n

# part 1: total instructions over all barcodes
print("part 1:", sum(shortest(c) for c in codes))

# part 2: drop the newlines, the whole file is one giant barcode
print("part 2:", shortest("".join(codes)))
