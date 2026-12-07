asosiy = input("asosiy playlist: ").split()
sevimli = input("sevimli plalist: ").split()

faqat_sevimli = set(sevimli) - set(asosiy)
umumiy = set(asosiy) & set(sevimli)

print("Faqat sevimli: ", faqat_sevimli)
print("Umumiy: ", umumiy)