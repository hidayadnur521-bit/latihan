suhu = 0
while suhu < 100:
    print(suhu)
    suhu += 40

print("\n")

makan = input("kenyang belum? : ")
while makan == "belum":
    print ("makan lagi")
    makan = input("kenyang belum? : ")
print("sudah kenyang")

print("\n")

key = input("Masukkan Password : ")
while key != "pemrograman26":
    print("PASSWORD SALAH, COBA LAGI!!!")
    key = input("Masukkan Password : ")
print("PASSWORD BENAR, SELAMAT DATANG")

print("\n")

rahasia = 7
tebakan = int(input("Masukkan Tebakan Rahasia : "))
while tebakan != rahasia:
    print("Tebakan Salah")
    if tebakan <rahasia:
        print("Tebakan Terlalu Kecil")
    else:
        print("Tebakan Terlalu Besar")
    tebakan = int(input("Masukkan Tebakan Rahasia : "))
    print("Angka Tebakan Benar")