unclean_barcode = ""
with open("input4.txt", "r") as file:
    unclean_barcode = file.read().splitlines()
barcodes = [("".join(unclean_barcode))]
total = 0
for code in barcodes:
    for p in range(1, len(code) + 1):
        pattern = {}
        ok = True
        for i in range(len(code)):
            if code[i] == "?":
                continue
            else:
                btn = i % p
                if btn not in pattern:
                    pattern[btn] = code[i]
                elif pattern[btn] != code[i]:
                    ok = False
                if ok == False:
                    break
        else:
            total += p
            break

print(total)
