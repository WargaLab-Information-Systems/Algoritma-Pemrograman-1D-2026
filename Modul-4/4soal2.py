total_gaji = 0

for hari in range(1, 8):
    print("Hari ke-", hari)

    lembur = int(input("Jam lembur (0 jika tidak ada): "))
    while lembur < 0 or lembur == 5 or lembur == 7:
        print("Input tidak sesuai ketentuan, silakan masukkan ulang.")
        lembur = int(input("Jam lembur (0 jika tidak ada): "))

    shift = input("Shift malam? (ya/tidak): ")
    while shift != "ya" and shift != "tidak":
        shift = input("Shift malam? (ya/tidak): ")

    if lembur <= 3:
        upah_lembur = lembur * 25000
    elif lembur == 4:
        upah_lembur = 100000
    elif lembur == 6:
        upah_lembur = 200000
    elif lembur == 8:
        upah_lembur = 300000
    else:
        print("Jumlah lembur melebihi batas yang ditentukan.")
        upah_lembur = 0

    gaji_harian = 100000 + upah_lembur + (50000 if shift == "ya" else 0)
    total_gaji += gaji_harian
    print("Gaji hari ini: Rp" + str(gaji_harian))

print("TOTAL GAJI MINGGUAN: Rp" + str(total_gaji))