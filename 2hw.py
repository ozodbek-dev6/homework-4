filial1 = input("1-filialdagilari kiriting: ").split()
filial2 = input("2-filialdagi kiriting: ").split()

faqat_1 = list(set(filial1) - set(filial2))
faqat_2 = list(set(filial2) - set(filial1))
umumiy = list(set(filial1) & set(filial2))

faqat_1.sort()
faqat_2.sort()
umumiy.sort()

print("Faqat 1-filialda : ", faqat_1)
print("Faqat 2-filialda : ", faqat_2)
print("Umumiy: ", umumiy)