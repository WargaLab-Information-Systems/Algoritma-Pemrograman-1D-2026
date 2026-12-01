
# Meminta input tinggi menara
while True:
    n = int(input("Masukkan tinggi setengah menara (2-15): "))

    if 2 <= n <= 15:
        break
    else:
        print("Input tidak valid! Masukkan angka 2 sampai 15.")

# Bagian atas menara
for i in range(1, n + 1):
    # Membuat spasi agar rata tengah
    print(" " * (n - i), end="")

    # Angka naik
    for j in range(1, i + 1):
        print(j % 10, end="")

    # Angka turun
    for j in range(i - 1, 0, -1):
        print(j % 10, end="")

    print()

# Bagian bawah menara
for i in range(n - 1, 0, -1):
    # Membuat spasi agar rata tengah
    print(" " * (n - i), end="")

    # Angka naik
    for j in range(1, i + 1):
        print(j % 10, end="")

    # Angka turun
    for j in range(i - 1, 0, -1):
        print(j % 10, end="")

    print()

