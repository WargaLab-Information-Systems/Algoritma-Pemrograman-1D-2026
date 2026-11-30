
def pelanggan(n):
    if n == 1 or n == 2:
        return 1
    return pelanggan(n - 1) + pelanggan(n - 2)


N = int(input("Masukkan hari ke-N: "))


if N > 0:
    print(f"Jumlah pelanggan pada hari ke-{N} adalah {pelanggan(N)} orang")
else:
    print("N harus berupa bilangan bulat positif!")