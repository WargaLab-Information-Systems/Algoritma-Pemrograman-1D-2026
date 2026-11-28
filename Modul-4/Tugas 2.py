total_gaji = 0

for i in range(1, 8):
    print(f"hari ke-{i} ")

    while True:
        lembur = int(input("masukkan jam lembur: "))
        if lembur < 0 or lembur in (5, 7):
            print("jam lembur tidak sesuai ketentuan, ulangi!")
        else:
            break
        
    shift = input("shift malam? (y/n)")

    if lembur == 0:
        upah_lembur = 0
    elif 1 <= lembur <= 3:
        upah_lembur = lembur * 25000
    elif lembur == 4:
        upah_lembur = 100000
    elif lembur == 6:
        upah_lembur = 200000
    elif lembur ==3:
        upah_lembur = 300000
    else:
        print("jumlah lembur melebihi batas yang ditentukan.")
        upah_lembur = 0

    tambahan = 50000 if shift.lower() == "y" else 0

    gaji_hari = 100000 + upah_lembur + tambahan
    total_gaji += gaji_hari

print(f"total gaji mingguan: Rp{total_gaji:,}")
