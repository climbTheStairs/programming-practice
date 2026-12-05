highest = 0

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

while True:
    elf, more = get_elf()
    if elf > highest:
        highest = elf
    if not more:
        break

print(highest)
