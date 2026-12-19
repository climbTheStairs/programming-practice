seed, beg, n = (ln.rstrip("\n").split(": ")[1] for ln in open("input.txt"))
assert len(seed) > 1 # prevent inf loop
beg, n = int(beg), int(n)

# p1
passwd = seed
i = 0
while len(passwd) < beg + n - 1:
    passwd += passwd[i+i::-1][:i+1]
    i += 1
print(passwd[beg-1:][:n])

# p2
from math import ceil, sqrt

def sec(i):
    # solve for ceil(x) when x(x+1)/2=i, using quadratic formula
    return ceil((sqrt(1 + 8*i) - 1) / 2)

def charat(i):
    while i > len(seed):
        i -= len(seed)
        s = sec(i)
        i = s + s*(s+1)//2 - i
    return seed[i-1]

print("".join(charat(i) for i in range(beg+100000000000000, beg+100000000000000+n)))
# This also works for p1, ofc.

