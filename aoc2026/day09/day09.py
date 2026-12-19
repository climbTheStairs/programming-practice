# input
CHARS = "|-F7LJ.#"
B = tuple(list(ln.rstrip("\n")) for ln in open("input.txt"))

# p1.1
N, M = len(B), len(B[0])
TRACES_BY_ADJACENT = dict(zip((
    (1, 1, 0, 0),
    (0, 0, 1, 1),
    (1, 0, 1, 0),
    (1, 0, 0, 1),
    (0, 1, 1, 0),
    (0, 1, 0, 1),
), CHARS))
def set_trace(i, j):
    dirs = (
        int(i+1 <  N and B[i+1][j] in "|JL"),
        int(i-1 >= 0 and B[i-1][j] in "|7F"),
        int(j+1 <  M and B[i][j+1] in "-J7"),
        int(j-1 >= 0 and B[i][j-1] in "-LF"),
    )
    if dirs in TRACES_BY_ADJACENT:
        B[i][j] = TRACES_BY_ADJACENT[dirs]
        return True
    dirs = (
        int(i+1 <  N and B[i+1][j] in "|JL."),
        int(i-1 >= 0 and B[i-1][j] in "|7F."),
        int(j+1 <  M and B[i][j+1] in "-J7."),
        int(j-1 >= 0 and B[i][j-1] in "-LF."),
    )
    if dirs in TRACES_BY_ADJACENT:
        B[i][j] = TRACES_BY_ADJACENT[dirs]
        return True
    return False

made_changes = True
while made_changes:
    made_changes = False
    for i, row in enumerate(B):
        for j, t in enumerate(row):
            if t == ".":
                made_changes = set_trace(i, j) or made_changes

# p1.2
COSTS = dict(zip(CHARS, (2, 3, 5, 7, 11, 13)))
tot = 0
for i, row in enumerate(B):
    for j, t in enumerate(row):
        tot += COSTS.get(t, 0) * (1 + i + j*1000)
print(tot)

# only for visualization and debugging
import sys

DISP = dict(zip(CHARS, (" │", "──", " ┌", "─┐", " └", "─┘", " .", " #")))
def disp():
    for t0, *row in B:
        print(DISP[t0][1], end="", file=sys.stderr)
        for t in row:
            print(DISP[t], end="", file=sys.stderr)
        print(file=sys.stderr)
disp()

