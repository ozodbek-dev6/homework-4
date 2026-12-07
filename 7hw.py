matn = input("matn kiritin: ").split()

yordamchi = ["va", "bilan", "uchun"]

natija = []

for soz in matn:
    if soz.lower() not in yordamchi:
        natija.append(soz)

print("Tozalangan: ", natija)
print("Noyob soni: ", len(set(natija)))