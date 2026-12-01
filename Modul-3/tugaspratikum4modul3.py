
# Program Seleksi Beasiswa Mahasiswa

jumlah_penuh = 0

for i in range(10):
    print("\nData Mahasiswa ke-", i + 1)

    nama = input("Masukkan nama mahasiswa: ")
    ipk = float(input("Masukkan IPK: "))

    # Memeriksa IPK mahasiswa
    if ipk < 3.00:
        print("Nama:", nama)
        print("Hasil: Tidak memenuhi syarat beasiswa.")
        continue

    penghasilan = int(input("Masukkan penghasilan orang tua: "))

    # Menentukan jenis beasiswa
    if penghasilan <= 3000000:
        if jumlah_penuh < 3:
            status = "Beasiswa Penuh"
            jumlah_penuh += 1
        else:
            status = "Kuota beasiswa penuh sudah habis."

    elif penghasilan <= 5000000:
        status = "Beasiswa Sebagian"

    else:
        status = "Tidak Mendapatkan Beasiswa"

    print("Nama:", nama)
    print("IPK:", ipk)
    print("Penghasilan Orang Tua: Rp", penghasilan)
    print("Hasil Seleksi:", status)

    # Memeriksa kuota beasiswa penuh
    if jumlah_penuh == 3:
        print("\nKuota beasiswa penuh telah terpenuhi.")
        print("Proses seleksi dihentikan.")
        break

# Menampilkan hasil akhir
print("\n===== HASIL AKHIR SELEKSI =====")
print("Jumlah penerima beasiswa penuh:", jumlah_penuh)
