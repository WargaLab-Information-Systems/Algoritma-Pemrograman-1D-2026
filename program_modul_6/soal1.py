daftar_anggota = []

while True:
    nama = input("Masukkan nama calon anggota (ketik 'selesai' untuk berhenti): ")
    if nama.lower() == "selesai":
        break
    daftar_anggota.append(nama)

print("=== HASIL EVALUASI ===")
for nama in daftar_anggota:
    if nama == "admin" or len(nama) < 4:
        print(f"Nama '{nama}' tidak valid")
    else:
        print(f"Nama '{nama}' valid")

penyusup = input("\nMasukkan nama yang dicurigai sebagai penyusup: ")

if penyusup in daftar_anggota:
    daftar_anggota.remove(penyusup)
    print(f"Nama '{penyusup}' berhasil dihapus dari pendaftaran")
else:
    print(f"Nama '{penyusup}' tidak ditemukan dalam pendaftaran")

print("Daftar anggota akhir:", daftar_anggota)