total_gaji = 0  
gaji_pokok_harian = 100000
bonus_shift_malam = 50000

print("=== Program Penghitung Gaji Mingguan Karyawan (7 Hari) ===")
for hari in range(1, 2):
    print(f"Hari ke-{hari}")
    
    jam_lembur = int(input("Masukkan jam lembur (0-8 jam, atau >8 jika melebihi batas): "))
    while jam_lembur < 0:
        print("Jam lembur tidak boleh bernilai negatif. Silakan masukkan ulang.")
        jam_lembur = int(input("Masukkan jam lembur (0-8 jam, atau >8 jika melebihi batas): "))

    upah_lembur = 0
    if 1 <= jam_lembur <= 3:
        upah_lembur = jam_lembur * 25000
    elif jam_lembur == 4:
        upah_lembur = 100000
    elif jam_lembur == 6:
        upah_lembur = 200000
    elif jam_lembur == 8:
        upah_lembur = 300000
    elif jam_lembur > 8:
        print("Pemberitahuan: Jumlah lembur melebihi batas yang ditentukan! Upah lembur tidak dihitung.")
        upah_lembur = 0
    else:
        upah_lembur = 0  
        
    shift_malam = input("Apakah bekerja pada shift malam? (y/t): ")
    if shift_malam == 'ya' or shift_malam == 'Y'or shift_malam == 'YA':
        tambahan_shift = bonus_shift_malam
    else:
        tambahan_shift = 0

    gaji_harian = gaji_pokok_harian + upah_lembur + tambahan_shift
    total_gaji += gaji_harian 

    print(f"Gaji hari ke-{hari}: Rp {gaji_harian:,}")
    print("shift malam", shift_malam)

print()
print(f"TOTAL GAJI MINGGUAN KARYAWAN: Rp {total_gaji:,}")