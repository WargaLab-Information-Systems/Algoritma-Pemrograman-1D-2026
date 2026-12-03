n = int(input("Masukkan hari ke-N: "))

def pelanggan(n):
    if n <= 2:               
        return 1
    return pelanggan(n - 1) + pelanggan(n - 2)   

if n > 0:
    print(f"Jumlah pelanggan pada hari ke-{n} adalah {pelanggan(n)} orang")
else:
    print("N harus bilangan bulat positif")

pelanggan(n)