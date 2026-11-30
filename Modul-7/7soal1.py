tugas = {}

while True:
    menu = input("Pilih menu: ")

    if menu == "1":
        nama = input("Nama tugas: ").strip()
        if nama and nama not in tugas:
            tugas[nama] = "Belum"
            print("Tugas ditambahkan.")
        else:
            print("Nama kosong atau tugas sudah ada.")
    elif menu == "2":
        if not tugas:
            print("Belum ada tugas.")
        for nama, status in tugas.items():
            print(f"- {nama}: {status}")
    elif menu in ("3", "4"):
        nama = input("Nama tugas: ").strip()
        try:
            if menu == "3":
                tugas[nama]  
                tugas[nama] = "Selesai"
                print("Tugas ditandai selesai.")
            else:
                del tugas[nama]
                print("Tugas dihapus.")
        except KeyError:
            print("Tugas tidak ditemukan.")
    elif menu == "5":
        selesai = list(tugas.values()).count("Selesai")
        print(f"Selesai: {selesai} | Belum: {len(tugas) - selesai}")
    elif menu == "0":
        break
    else:
        print("Menu tidak valid.")