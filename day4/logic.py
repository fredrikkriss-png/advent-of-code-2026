import itertools

barcodes = []
instructions_count = 0

big_boy_barcode=""


with open("day4/input.txt", "r") as file:
    barcodes = file.read().splitlines()


def printer(barcode):
    global instructions_count

    list_of_unique = []
    for character in barcode:
        if character != "?" and character not in list_of_unique:
            list_of_unique.append(character)

    # 0 eller 1 unik bokstav: én instruksjon holder
    if len(list_of_unique) <= 1:
        instructions_count += 1
        return

    fant_en = False
    for lengde in range(1, len(barcode) + 1):
        for kombo in itertools.product(list_of_unique, repeat=lengde):
            verdi = 0
            l = len(kombo)
            for i in range(len(barcode)):
                if barcode[i] != "?" and barcode[i] != kombo[i % l]:
                    verdi = 1
                    break

            if verdi == 0:
                instructions_count += l
                fant_en = True
                break

        if fant_en:
            break


#DEL1
#for barcode in barcodes:
#    printer(barcode)

#DEL2
for barcode in barcodes:
    big_boy_barcode+=barcode
    printer(big_boy_barcode)




print(instructions_count)