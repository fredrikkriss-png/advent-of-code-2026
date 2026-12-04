def min_instructions(barcode):
    n = len(barcode)
    for p in range(1, n + 1):
        farger = {}          # gruppe (i % p) -> farge
        ok = True
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            gruppe = i % p
            if gruppe not in farger:
                farger[gruppe] = c
            elif farger[gruppe] != c:
                ok = False
                break
        if ok:
            return p
    return n


with open("day4/input.txt") as file:
    barcode = file.read().replace("\n", "")

print(min_instructions(barcode))