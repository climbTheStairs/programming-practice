import itertools, re

ops = {
    "#": lambda n, x, y: n * 10 + int(x),
    "*": lambda n, x, y: n * int(y),
    "/": lambda n, x, y: n // int(y),
    "-": lambda n, x, y: int(str(n).replace(x, y)),
    "o": lambda n, x, y: int(f"{n:o}"),
    "b": lambda n, x, y: n // 10,
}
p = re.compile(r"^([0-9]?)([^0-9])[^0-9]*([0-9]?)[#]?$")
btns = [p.search(b+"#").groups() for b in input()[1:-1].split("] [")]

reachable_by = [set(), {0}]
while (reachable_in_n_minus_1 := reachable_by[-1] - reachable_by[-2]):
    new_reachable_by = reachable_by[-1].copy()
    for n, (x, op, y) in itertools.product(reachable_in_n_minus_1, btns):
        if (r := ops[op](n, x, y)) < 10000:
            new_reachable_by.add(r)
    reachable_by.append(new_reachable_by)
reachable_by = reachable_by[1:-1]

print(sum(reachable_by[3]))
print(sum(reachable_by[-1]))
