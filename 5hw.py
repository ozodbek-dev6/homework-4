user1 = input("1-dosti: ").split()
user2 = input("2-dosti: ").split()

umumiy = list(set(user1) & set(user2))
faqat_1 = list(set(user1) - set(user2))
faqat_2 = list(set(user2) - set(user1))

umumiy.sort()
faqat_1.sort()
faqat_2.sort()

print("Umumiy =", umumiy)
print("Faqat 1 =", faqat_1)
print("Faqat 2 =", faqat_2)