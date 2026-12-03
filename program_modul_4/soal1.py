jumlah_baris = int(input("Masukkan jumlah baris lampu: "))
jumlah_lampu = int(input("Masukkan jumlah lampu pada setiap baris: "))

for baris in range(1, jumlah_baris + 1):
    print(f"Memeriksa Baris ke-{baris} ")
    
    for lampu in range(1, jumlah_lampu + 1):
        if lampu % 2 == 0:
            print(f"Lampu ke-{lampu}: berfumgsi normal")
        else:
            print(f"Lampu ke-{lampu}: tidak berfungsi, mengalami gangguan")
print("Pemeriksaan selesai. Harap segera memeriksa sumber listrik utama taman.")