graph = {}
for ln in open("input.txt"):
    x, rest = ln.rstrip("\n").split("-")
    for y in rest.split(","):
        graph[x] = graph.get(x, set()) | {y}
        graph[y] = graph.get(y, set()) | {x}
corners = [k for k, v in graph.items() if len(v) == 2]

# p1
visited = set()
at = set(corners)
while len(at) > 1:
    visited |= at
    at = {n for k in at for n in graph[k]} - visited
print(*at)

# p2
def dist(x, y):
    n = 0
    visited = set()
    at = {x}
    while y not in at:
        visited |= at
        at = {n for k in at for n in graph[k]} - visited
        n += 1
    return n

corners = sorted(corners, key=lambda k: dist(corners[0], k))
width = dist(*corners[:2])
def coord_rel(n):
    a, b, c, _ = corners
    dist_a = dist(a, n)
    x = (dist_a + dist(b, n) - width) // 2
    y = (dist_a + dist(c, n) - width) // 2
    return (x, y)

x0, y0 = coord_rel("2026")
x1, y1 = coord_rel("1")
x2, y2 = coord_rel("2")
if abs(x1 - x2) != (47 - 29):
    y0, x0 = x0, y0
    y1, x1 = x1, y1
    y2, x2 = x2, y2
if (x1 - x2) != (47 - 29):
    x0 *= -1
    x1 *= -1
if (y1 - y2) != (30 - 59):
    y0 *= -1
    y1 *= -1
print(f"{x0 + 47 - x1},{y0 + 30 - y1}")

