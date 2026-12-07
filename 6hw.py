kirganlar = input("kirganlar:").split()
chiqqanlar = input("chiqanlar: ").split()

kirganlar = set(kirganlar)
chiqqanlar = set(chiqqanlar)

natija = kirganlar - chiqqanlar

print(natija)