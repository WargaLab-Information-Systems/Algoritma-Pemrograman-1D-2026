baris = int(input("Masukkan jumlah baris lampu :"))
lampu = int(input("masukkan jumlah lampu per baris :"))

for i in range(1, baris + 1):
    for j in range(1, lampu + 1):
        if j % 3 == 0:
            print(f"baris {i}, lampu {j}: mengalami gangguan")
        else :
            print(f"baris {i}, lampu {j}: berfungsi normal")

print("periksa sumber listrik utama taman.")
