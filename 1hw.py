mahsulotlar = input("mahsuloti kiriting: ").split(",")

natija = list(set(mahsulotlar))
natija.sort()

natija = tuple(natija)

print(natija)