# SOAL 1: Pemeriksaan Lampu Taman Kota (Pak Dimas)
# Jumlah baris lampu             = input pengguna (contoh: 3)
# Jumlah lampu tiap baris        = input pengguna (contoh: 6)
# Nomor lampu awal tiap baris    = 1
# Pembagi untuk cek gangguan     = 3
# Syarat lampu gangguan          = nomor % 3 == 0 contoh: lampu 3 dan 6)
# Syarat lampu berfungsi normal  = nomor % 3 != 0 (contoh: lampu 1, 2, 4, 5)

#penyelesaian
jumlah_baris = int(input("Masukkan jumlah baris lampu: "))
jumlah_lampu = int(input("Masukkan jumlah lampu pada setiap baris: "))
for baris in range(1,jumlah_baris + 1):
    print(f"\nBaris {baris}")
    for lampu in range(1, jumlah_lampu + 1):
        if lampu % 3 == 0:
            print(f"  Lampu {lampu}: mengalami gangguan")
        else:
            print(f"  Lampu {lampu}: berfungsi normal")
        
 


