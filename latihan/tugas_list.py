penumpang =["William", "Kate", "Anderson", "Jame", "Mady"]
print(penumpang)

penumpang.append("Jones")
print(penumpang)

penumpang[2] = "Grace"
print(penumpang)

cek = "Thompson" in penumpang
print(cek)

penumpang = sorted(penumpang)
print(penumpang)

for i in penumpang:
    print(i)

penumpang.clear()
print(penumpang)
