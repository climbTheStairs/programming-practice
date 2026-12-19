f = open("input.txt")
S = tuple([] if c == " " else [c] for c in f.readline().rstrip("\n")[1::4])
while (ln := f.readline().rstrip("\n"))[0] == "[":
    for i, c in enumerate(ln[1::4]):
        if c != " ":
            S[i].append(c)
kk = ln[1::4]
S1 = dict(zip(kk, (s[::-1] for s in S)))
S2 = dict(zip(kk, (s[::-1] for s in S)))
assert not f.readline().rstrip("\n")
for ln in f:
    n, a, b = ln.rstrip("\n").split(" ")[1::2]
    n = int(n)
    S1[b].extend(S1[a][:-n-1:-1]),
    S2[b].extend(S2[a][-n:])
    del S1[a][-n:]
    del S2[a][-n:]
print("".join(S1[k][-1] for k in kk))
print("".join(S2[k][-1] for k in kk))
