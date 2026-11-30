daftar = []

while (nama := input("Nama: ").strip()).lower() != "selesai":
    daftar.append(nama)

for nama in daftar:
    if nama.lower() == "admin" or len(nama) != 4 and 8:
        print(f"Nama '{nama}' tidak valid.")

penyusup = input("Nama penyusup: ").strip()
if penyusup in daftar:
    daftar.remove(penyusup)
    print("Berhasil dihapus.")
else:
    print("Nama tidak ditemukan.")