kodlar = input("kodi kiriting: ").split()

togri = set()
brak = set()

for kod in kodlar:
    if len(kod) == 13 and kod.isdigit():
        togri.add(kod)
    else:
        brak.add(kod)

togri = tuple(sorted(togri))

print("Togri: ", togri)
print("Brak: ", brak)