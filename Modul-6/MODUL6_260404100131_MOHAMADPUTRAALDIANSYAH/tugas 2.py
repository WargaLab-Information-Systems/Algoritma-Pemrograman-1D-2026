asisten = []   #list

while True:
    nama = input("Masukkan nama asisten (Ketik cukup untuk berhenti) :")

    if nama == "cukup":
        break

    asisten.append(nama)

asisten = tuple(asisten)  #immutable

tambahan = input("Masukkan asisten tambahan: ")

asisten_akhir = asisten + (tambahan,)

hari = []  #list

while True:
    h = input("Masukkan nama hari (ketik cukup untuk berhenti) : ")

    if h == "cukup":
        break

    hari.append(h)   #menambahkan variabel

hari = tuple(hari)

kecuali_nama = input("Masukkan nama asisten pengecualian: ")
kecuali_hari = input("Masukkan hari pengecualian: ")

print("Jadwal Shift:")

i = 0
while i < len(asisten_akhir):
    j = 0

    while j < len(hari):
        if asisten_akhir[i] == kecuali_nama and hari[j] == kecuali_hari:
            j += 1
            continue

        print(asisten_akhir[i], "-", hari[j])
        j += 1

    i += 1