#nomor 1

awal = int(input("masukkan batas awal: "))
akhir = int(input("masukkan batas akhir: "))

for i in range (awal, akhir, +1):
    if i % 4 == 0:
        continue
    elif i % 3 == 0:
        print("*")
    else:
        print(i)
