
# Menginput nama asisten awal
asisten_awal = []

while True:
    nama = input("Masukkan nama asisten (ketik 'cukup' untuk selesai): ")

    if nama.lower() == "cukup":
        break

    asisten_awal.append(nama)

# Mengunci data asisten awal menjadi tuple
asisten_awal = tuple(asisten_awal)

# Menginput satu asisten tambahan
tambahan = input("\nMasukkan nama asisten tambahan: ")

# Menggabungkan data ke dalam list baru
asisten_akhir = list(asisten_awal) + [tambahan]

# Menginput nama hari tugas
hari_tugas = []

while True:
    hari = input("Masukkan hari tugas (ketik 'cukup' untuk selesai): ")

    if hari.lower() == "cukup":
        break

    hari_tugas.append(hari)

# Mengunci data hari menjadi tuple
hari_tugas = tuple(hari_tugas)

# Menginput pengecualian jadwal
nama_pengecualian = input("\nMasukkan nama asisten yang dikecualikan: ")
hari_pengecualian = input("Masukkan hari yang dikecualikan: ")

# Membuat jadwal shift

for nama in asisten_akhir:
    for hari in hari_tugas:

        if nama == nama_pengecualian and hari == hari_pengecualian:
            continue

        print(nama, "-", hari)

