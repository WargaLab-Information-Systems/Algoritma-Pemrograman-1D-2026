tugas = {}

while True:
    print("\n=== TO-DO LIST ===")
    print("1. Tambah tugas")
    print("2. Tampilkan semua tugas")
    print("3. Tandai tugas selesai")
    print("4. Hapus tugas")
    print("5. Jumlah tugas selesai dan belum")
    print("6. Keluar")
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nama = input("Nama tugas: ")
        tugas[nama] = "Belum selesai"
        print(nama, "berhasil ditambahkan")
    elif pilihan == "2":
        if len(tugas) == 0:
            print("Belum ada tugas")
        else:
            for nama, status in tugas.items():
                print(nama, "-", status)
    elif pilihan == "3":
        nama = input("Nama tugas yang selesai: ")
        try:
            if tugas[nama] == "Selesai":
                print(nama, "sudah selesai sebelumnya")
            else:
                tugas[nama] = "Selesai"
                print(nama, "ditandai selesai")
        except KeyError:
            print("Tugas tidak ditemukan")
    elif pilihan == "4":
        nama = input("Nama tugas yang dihapus: ")
        try:
            del tugas[nama]
            print(nama, "berhasil dihapus")
        except KeyError:
            print("Tugas tidak ditemukan")

    elif pilihan == "5":
        selesai = list(tugas.values()).count("Selesai")
        belum = len(tugas) - selesai
        print("Tugas selesai:", selesai)
        print("Tugas belum selesai:", belum)
    
    elif pilihan == "6":
        print("Program selesai")
        break
    else:
        print("Menu tidak tersedia")
