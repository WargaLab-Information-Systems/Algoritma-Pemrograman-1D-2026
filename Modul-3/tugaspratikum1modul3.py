
jumlah_penumpang = 0
total_pendapatan = 0
total_jarak = 0
jarak_terjauh = 0

while True:
    jarak = int(input("Masukkan jarak tempuh (km): "))

    if jarak == 0:
        break

    if jarak < 0:
        print("Jarak tidak valid! Silakan masukkan ulang.")
        continue

    jumlah_penumpang += 1
    total_jarak += jarak

    # Menghitung tarif berdasarkan jarak
    if jarak <= 5:
        tarif = 3000
    elif jarak <= 15:
        tarif = 3000 + (jarak - 5) * 1000
    else:
        tarif = 13000 + (jarak - 15) * 500

    # Diskon 50% setiap penumpang ke-5
    if jumlah_penumpang % 5 == 0:
        tarif = tarif * 0.5
        print("Selamat! Anda mendapat diskon 50%.")

    total_pendapatan += tarif

    # Mencari jarak terjauh
    if jarak > jarak_terjauh:
        jarak_terjauh = jarak

    print("Tarif yang harus dibayar: Rp", int(tarif))
    print("-----------------------------")

# Menghitung rata-rata jarak
if jumlah_penumpang > 0:
    rata_rata = total_jarak / jumlah_penumpang
else:
    rata_rata = 0

# Menampilkan hasil akhir
print("\n===== LAPORAN PENDAPATAN BUS =====")
print("Jumlah penumpang :", jumlah_penumpang)
print("Total pendapatan : Rp", int(total_pendapatan))
print("Jarak terjauh    :", jarak_terjauh, "km")
print("Rata-rata jarak  :", rata_rata, "km")
