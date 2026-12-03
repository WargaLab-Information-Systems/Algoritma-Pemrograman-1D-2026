# dictionary kosong: key = nama tugas, value = status tugas
tugas = {}

pilihan = ""
while pilihan != "6":
    print("\n=== TO-DO LIST ===")
    print("1. Tambah tugas")
    print("2. Tampilkan semua tugas")
    print("3. Tandai tugas selesai")
    print("4. Hapus tugas")
    print("5. Jumlah tugas selesai dan belum selesai")
    print("6. Keluar")
    pilihan = input("Pilih menu: ")

    # ===== 1. Tambah tugas =====
    if pilihan == "1":
        nama = input("Nama tugas: ").strip()
        if nama == "":
            print("Nama tugas tidak boleh kosong!")
        elif nama in tugas:
            print("Tugas sudah ada!")
        else:
            tugas[nama] = "Belum Selesai"
            print("Tugas berhasil ditambahkan.")

    # ===== 2. Tampilkan semua tugas =====
    elif pilihan == "2":
        if len(tugas) == 0:
            print("Belum ada tugas.")
        else:
            print("\nDaftar tugas:")
            nomor = 1
            for nama in tugas:
                print(f"{nomor}. {nama} - {tugas[nama]}")
                nomor += 1

    # ===== 3. Tandai tugas selesai =====
    elif pilihan == "3":
        nama = input("Nama tugas yang selesai: ").strip()
        if nama in tugas:
            if tugas[nama] == "Selesai":
                print("Tugas ini sudah ditandai selesai.")
            else:
                tugas[nama] = "Selesai"
                print("Tugas berhasil ditandai selesai.")
        else:
            print("Tugas tidak ditemukan!")

    # ===== 4. Hapus tugas =====
    elif pilihan == "4":
        nama = input("Nama tugas yang dihapus: ").strip()
        if nama in tugas:
            del tugas[nama]
            print("Tugas berhasil dihapus.")
        else:
            print("Tugas tidak ditemukan!")

    # ===== 5. Jumlah tugas selesai dan belum selesai =====
    elif pilihan == "5":
        selesai = 0
        belum = 0
        for nama in tugas:
            if tugas[nama] == "Selesai":
                selesai += 1
            else:
                belum += 1
        print("Tugas selesai       :", selesai)
        print("Tugas belum selesai :", belum)

    elif pilihan != "6":
        print("Menu tidak valid!")

print("Terima kasih!")