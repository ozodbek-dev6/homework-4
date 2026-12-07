togri = input("javoblarini kiriting: ").split()
talaba = input("talaba javobi: ").split()

xato = set()

for i in range(len(togri)):
    if togri[i] != talaba[i]:
        xato.add(i + 1)

foiz = len(xato) * 100 // len(togri)

print("Xato_foiz =", foiz)
print("Xato_savollar =", xato)