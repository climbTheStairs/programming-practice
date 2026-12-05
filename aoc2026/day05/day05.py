import itertools, re

ops = {
    "#": lambda n, x, y: f"{n or ""}{x}",
    "*": lambda n, x, y: str(n * int(y)),
    "/": lambda n, x, y: str(n // int(y)),
    "-": lambda n, x, y: str(n).replace(x, y),
    "o": lambda n, x, y: f"{n:o}",
    "b": lambda n, x, y: str(n)[:-1] or "0",
}
p = re.compile(r"^([0-9]?)([^0-9])[^0-9]*([0-9]?)[#]?$")
btns = [p.search(b+"#").groups() for b in input()[1:-1].split("] [")]

def press_btn(n, x, op, y):
    if len(m := ops[op](n, x, y)) > 4:
        return n
    return int(m)

reachable_by = [set(), {0}]
while (reachable_in_n_minus_1 := reachable_by[-1] - reachable_by[-2]):
    new_reachable_by = reachable_by[-1].copy()
    for n, btn in itertools.product(reachable_in_n_minus_1, btns):
        new_reachable_by.add(press_btn(n, *btn))
    reachable_by.append(new_reachable_by)
reachable_by = reachable_by[1:-1]

print(sum(reachable_by[3]))
print(sum(reachable_by[-1]))
