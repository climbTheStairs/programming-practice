highest = []

def get_elf():
    curr = 0
    while True:
        ln = input()
        if ln == "":
            return curr
        curr += int(ln)

def store_highest(curr):
    for i, v in enumerate(highest):
        if curr < v:
            highest.insert(i, curr)
            return
    highest.append(curr)

while True:
    try:
        curr = get_elf()
    except EOFError:
        break
    store_highest(curr)

print(highest[-1])
print(sum(highest[-3:]))
