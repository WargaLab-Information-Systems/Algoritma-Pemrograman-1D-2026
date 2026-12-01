# # Fungsi menghitung faktorial
# def faktorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * faktorial(n - 1)

# # Input dari pengguna
# n = int(input("Masukkan bilangan: "))

# # Menampilkan hasil
# if n >= 0:
#     print("Faktorial dari", n, "adalah", faktorial(n))
# else:
#     print("Bilangan harus non-negatif!")

# Program Menghitung Jumlah Pelanggan Bu Lastri
# Menggunakan Fungsi Rekursif Fibonacci

def fibonacci(n):
    if n == 1 or n == 2:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Input jumlah hari
hari = int(input("Masukkan hari ke-N: "))

# Validasi input
if hari > 0:
    hasil = fibonacci(hari)
    print(f"Jumlah pelanggan pada hari ke-{hari} adalah {hasil} orang.")
else:
    print("Input harus berupa bilangan bulat positif!")
