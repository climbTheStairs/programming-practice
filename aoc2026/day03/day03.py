import sys

p1 = 0
p2 = 0
trees = set()
for r1, ln in enumerate(sys.stdin):
    ln = [c1 for c1, v in enumerate(ln) if v == "#"]
    for i, c1 in enumerate(ln):
        for c2 in ln[:i]:
            r3 = r1 - (c1 - c2)
            p1 += int({(r3, c2), (r3, c1)} <= trees)
        for r2, c2 in trees:
            if c2 <= c1:
                continue
            r3, c3 = (r1 - (c2 - c1), c1 - (r1 - r2))
            r4, c4 = (r2 - (c2 - c1), c2 - (r1 - r2))
            p2 += int({(r3, c3), (r4, c4)} <= trees)
        trees.add((r1, c1))
print(p1)
print(p1 + p2)
