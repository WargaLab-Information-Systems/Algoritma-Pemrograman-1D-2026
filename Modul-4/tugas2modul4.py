# diketahui
# - Jumlah hari kerja           = 7 hari
# - Gaji pokok                  = Rp100.000 per hari
# - Gaji pokok seminggu         = 7 x Rp100.000 = Rp700.000
# - Upah lembur:
#     1 jam                     = Rp25.000
#     2 jam                     = Rp50.000   (2 x Rp25.000)
#     3 jam                     = Rp75.000   (3 x Rp25.000)
#     4 jam                     = Rp100.000
#     6 jam                     = Rp200.000
#     8 jam                     = Rp300.000
#     lebih dari 8 jam          = Rp0, tampilkan pesan melebihi batas (5 dan 7 jam tidak disebutkan di soal)
# - Tambahan shift malam        = Rp50.000 per hari
# - Data input per hari         = jam lembur dan status shift malam

#penyelesaian

GAJI_POKOK = 100000       # per hari
TAMBAHAN_MALAM = 50000    # per hari shift malam

total_gaji = 0            # variabel akumulator

def rupiah(angka):
    """Format angka menjadi Rp dengan pemisah titik."""
    return "Rp" + f"{angka:,}".replace(",", ".")


for hari in range(1, 8):
    print(f"\n=== Hari ke-{hari} ===")

    
    while True:
        jam = int(input("Jam lembur: "))
        if jam < 0:
            print("Jam lembur tidak boleh negatif. Masukkan ulang.")
        elif jam in (5, 7):
            print("Jam lembur tidak sesuai ketentuan (5 dan 7 jam tidak berlaku). Masukkan ulang.")
        else:
            break

  
    while True:
        malam = input("Shift malam? (y/n): ").lower()
        if malam in ("y", "n"):
            break
        print("Masukkan 'y' atau 'n'.")

    
    if jam == 0:
        upah_lembur = 0
    elif 1 <= jam <= 3:
        upah_lembur = jam * 25000
    elif jam == 4:
        upah_lembur = 100000
    elif jam == 6:
        upah_lembur = 200000
    elif jam == 8:
        upah_lembur = 300000
    else:  # jam > 8
        print("Jumlah lembur melebihi batas yang ditentukan. Upah lembur tidak dihitung.")
        upah_lembur = 0

    # Tambahan shift malam
    tambahan = TAMBAHAN_MALAM if malam == "y" else 0

    gaji_hari = GAJI_POKOK + upah_lembur + tambahan
    total_gaji += gaji_hari

    print(f"Gaji hari ke-{hari}: {rupiah(gaji_hari)}")

print(f"\nTotal gaji mingguan: {rupiah(total_gaji)}")