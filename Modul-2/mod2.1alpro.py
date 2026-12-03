# Soal 2 - Siti di Supermarket KOPERASI NDESO
jumlah_barang = int(input("Jumlah jenis barang: "))
total = 0                                   # ★ 1. Akumulator, harus mulai dari 0

for i in range(1, jumlah_barang + 1):       # ★ 2. Perulangan sebanyak jenis barang
    harga = int(input(f"Harga barang ke-{i} (Rp): "))
    qty = int(input(f"Jumlah barang ke-{i}: "))
    total += harga * qty                    # ★ 3. Rumus inti: harga × qty, lalu dijumlahkan

# ★ 4. Urutan if-elif PENTING: dari promo terbesar ke terkecil.
#    Kelipatan 100.000 juga kelipatan 50.000 dan 10.000. Kalau urutannya
#    dibalik, promo yang kecil yang kena duluan. Hanya satu promo yang berlaku.
if total > 0 and total % 100000 == 0:       # ★ total > 0 supaya belanja Rp0 tidak dihitung gratis
    diskon, ket = 100, "Gratis (kelipatan Rp100.000)"
elif total > 0 and total % 50000 == 0:
    diskon, ket = 50, "Diskon 50% (kelipatan Rp50.000)"
elif total > 0 and total % 10000 == 0:
    diskon, ket = 20, "Diskon 20% (kelipatan Rp10.000)"
elif total >= 200000:                       # ★ Pakai >= karena "minimal Rp200.000" ikut dapat diskon
    diskon, ket = 10, "Diskon 10% (belanja >= Rp200.000)"
else:
    diskon, ket = 0, "Harga normal"

total_bayar = total - total * diskon // 100 # ★ 5. Rumus total bayar (// = pembagian bulat)

poin = "Poin Bertambah" if total_bayar > 0 else "Tidak Ada Poin"  # ★ 6. Ternary operator
#   Bentuknya: nilai_jika_benar if kondisi else nilai_jika_salah
#   Kalau gratis (total_bayar = 0), tidak ada poin.

print("\n=== STRUK KOPERASI NDESO ===")
print(f"Total belanja awal : Rp{total:,}".replace(",", "."))  # ★ 7. Format ribuan: , diganti .
print(f"Promo              : {ket}")
print(f"Total bayar        : Rp{total_bayar:,}".replace(",", "."))
print(f"Status poin        : {poin}")