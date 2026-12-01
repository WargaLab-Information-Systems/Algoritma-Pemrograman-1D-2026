# Diketahui:
# - Nilai n                     = input pengguna, bilangan bulat positif
# - Jumlah baris                = n baris
# - Angka piramida kiri (baris i)  = 1 sampai i
# - Angka piramida kanan (baris i) = i sampai 1 (cermin)
# - Spasi depan piramida kiri   = n - i spasi pada baris ke-i
#

# penyelesaian
n = int(input("Masukkan bilangan bulat positif n: "))
jarak = 4  # jumlah spasi pemisah antar piramida

for i in range(1, n + 1):
    # Spasi di depan piramida kiri
    for s in range(n - i):
        print(" ", end="")

    # Piramida kiri: 1 sampai i
    for angka in range(1, i + 1):
        print(angka, end="")

    # Jarak antar piramida
    for _ in range(jarak):
        print(" ", end="")

    # Piramida kanan (cermin): i sampai 1
    for angka in range(i, 0, -1):
        print(angka, end="")

    print()