# Fungsi untuk mengevaluasi kelayakan PC
def evaluasi_pc(status, ram):
    if status == "Normal" and ram >= 8:
        return "Layak"
    else:
        return "Tidak Layak"

# Membuat list untuk menyimpan data PC
inventaris = []

# Memasukkan jumlah PC
jumlah = int(input("Masukkan jumlah PC: "))

# Input data PC
for i in range(jumlah):
    print("\nData PC ke-", i + 1)

    nama = input("Masukkan nama PC: ")
    status = input("Masukkan status (Normal/Rusak): ")
    ram = input("Masukkan kapasitas RAM (GB): ")

    # Mengubah input RAM menjadi integer jika memungkinkan
    try:
        ram = int(ram)
    except ValueError:
        pass

    # Menyimpan data ke dalam list
    inventaris.append([nama, status, ram])

for pc in inventaris:
    nama = pc[0]
    status = pc[1]
    ram = pc[2]

    try:
        hasil = evaluasi_pc(status, ram)
    except TypeError:
        hasil = "Format RAM Kacau"

    # Mencetak hasil menggunakan manipulasi string
    print('{ "PC": "' + nama + '", "Status": "' + hasil + '" }')
