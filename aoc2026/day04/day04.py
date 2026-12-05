import sys

def shortest(ln):
    for minlen in range(1, len(ln)):
        if is_enough(list(ln), minlen):
            return minlen
    return len(ln)

def is_enough(ln, minlen):
    for i in range(minlen):
        ln[i] = next((c for c in ln[i::minlen] if c != "?"), "?")
    for i in range(len(ln)):
        if ln[i] not in ("?", ln[i % minlen]):
            return False
    return True

tot = 0
for ln in sys.stdin:
    tot += shortest(ln.rstrip("\n"))
print(tot)
