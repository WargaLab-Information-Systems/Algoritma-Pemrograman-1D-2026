
daftar_tugas = {}

while True:
    print("1. Tambah Tugas")
    print("2. Tampilkan Semua Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Hitung Tugas Selesai dan Belum")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        nama = input("Masukkan nama tugas: ")

        if nama in daftar_tugas:
            print("Tugas sudah ada!")
        else:
            daftar_tugas[nama] = "Belum Selesai"
            print("Tugas berhasil ditambahkan!")

    # 2. Menampilkan semua tugas
    elif pilihan == "2":
        if len(daftar_tugas) == 0:
            print("Belum ada tugas.")
        else:
            print("\nDaftar Tugas:")
            for nama, status in daftar_tugas.items():
                print(f"- {nama} : {status}")

    # 3. Menandai tugas selesai
    elif pilihan == "3":
        nama = input("Masukkan nama tugas: ")

        if nama in daftar_tugas:
            daftar_tugas[nama] = "Selesai"
            print("Tugas berhasil ditandai selesai!")
        else:
            print("Tugas tidak ditemukan!")

    # 4. Menghapus tugas
    elif pilihan == "4":
        nama = input("Masukkan nama tugas yang ingin dihapus: ")

        if nama in daftar_tugas:
            del daftar_tugas[nama]
            print("Tugas berhasil dihapus!")
        else:
            print("Tugas tidak ditemukan!")

    # 5. Menghitung jumlah tugas
    elif pilihan == "5":
        selesai = 0
        belum_selesai = 0

        for status in daftar_tugas.values():
            if status == "Selesai":
                selesai += 1
            else:
                belum_selesai += 1

   
        print("Tugas Selesai       :", selesai)
        print("Tugas Belum Selesai :", belum_selesai)

    elif pilihan == "6":
        print("Program To-Do List selesai.")
        break

    else:
        print("Pilihan tidak valid! Silakan pilih 1-6.")
