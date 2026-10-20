highest = []

def get_elf():
    curr = 0
    while True:
        try:
            l = input()
        except EOFError:
            return curr, False
        if l == "":
            return curr, True
        curr += int(l)

def store_highest(curr):
    for i, v in enumerate(highest):
        if curr < v:
            highest.insert(i, curr)
            return
    highest.append(curr)

while True:
    curr, more = get_elf()
    store_highest(curr)
    if not more:
        break

print(sum(highest[-3:]))
