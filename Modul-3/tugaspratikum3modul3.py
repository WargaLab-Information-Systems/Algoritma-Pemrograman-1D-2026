
# Program Pengelolaan Nilai 10 Mahasiswa

mahasiswa = []
jumlah_A = 0
jumlah_B = 0
jumlah_C = 0
jumlah_D = 0
jumlah_E = 0

total_nilai_akhir = 0

# Input data 10 mahasiswa
for i in range(10):
    print("\nData Mahasiswa ke-", i + 1)

    nama = input("Masukkan nama mahasiswa: ")
    tugas = float(input("Masukkan nilai tugas: "))
    uts = float(input("Masukkan nilai UTS: "))
    uas = float(input("Masukkan nilai UAS: "))

    # Menghitung nilai akhir
    nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)

    # Menentukan kategori nilai
    if nilai_akhir >= 85:
        kategori = "A"
        jumlah_A += 1
    elif nilai_akhir >= 75:
        kategori = "B"
        jumlah_B += 1
    elif nilai_akhir >= 65:
        kategori = "C"
        jumlah_C += 1
    elif nilai_akhir >= 50:
        kategori = "D"
        jumlah_D += 1
    else:
        kategori = "E"
        jumlah_E += 1

    # Menyimpan data mahasiswa
    mahasiswa.append({
        "nama": nama,
        "tugas": tugas,
        "uts": uts,
        "uas": uas,
        "akhir": nilai_akhir,
        "kategori": kategori
    })

    total_nilai_akhir += nilai_akhir

# Menampilkan seluruh data mahasiswa
print("\n========== DATA NILAI MAHASISWA ==========")

for m in mahasiswa:
    print("\nNama          :", m["nama"])
    print("Nilai Tugas   :", m["tugas"])
    print("Nilai UTS     :", m["uts"])
    print("Nilai UAS     :", m["uas"])
    print("Nilai Akhir   :", round(m["akhir"], 2))
    print("Kategori      :", m["kategori"])

# Mencari nilai tertinggi dan terendah
tertinggi = max(mahasiswa, key=lambda x: x["akhir"])
terendah = min(mahasiswa, key=lambda x: x["akhir"])

# Menghitung rata-rata
rata_rata = total_nilai_akhir / 10

# Menampilkan laporan akhir
print("\n========== LAPORAN AKHIR ==========")

print("Jumlah kategori A :", jumlah_A)
print("Jumlah kategori B :", jumlah_B)
print("Jumlah kategori C :", jumlah_C)
print("Jumlah kategori D :", jumlah_D)
print("Jumlah kategori E :", jumlah_E)

print("\nNilai Tertinggi:")
print("Nama        :", tertinggi["nama"])
print("Nilai Akhir :", round(tertinggi["akhir"], 2))

print("\nNilai Terendah:")
print("Nama        :", terendah["nama"])
print("Nilai Akhir :", round(terendah["akhir"], 2))

print("\nRata-rata Nilai Akhir :", round(rata_rata, 2))
