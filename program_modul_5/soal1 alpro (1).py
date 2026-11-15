def hitung_pelanggan(n):
    if n == 1 or n == 2:
        return 1
    elif n > 2:
        return hitung_pelanggan(n - 1) + hitung_pelanggan(n - 2)
    else:
        return 0

hari = int(input("Masukkan hari ke-N (bilangan bulat positif): "))

if hari > 0:
    hasil = hitung_pelanggan(hari)
    print(f"Jumlah pelanggan pada hari ke-{hari} adalah: {hasil}")
    print("Masukkan angka bulat positif!")