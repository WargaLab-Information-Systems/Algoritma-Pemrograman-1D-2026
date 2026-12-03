# dictionary utama kosong: key = nama playlist, value = dictionary lagu
# dictionary lagu: key = judul lagu, value = penyanyi
playlist = {}

pilihan = ""
while pilihan != "7":
    print("\n=== PENGELOLA PLAYLIST MUSIK ===")
    print("1. Buat playlist")
    print("2. Tambah lagu ke playlist")
    print("3. Tampilkan semua playlist beserta lagunya")
    print("4. Cari lagu")
    print("5. Hapus lagu dari playlist")
    print("6. Hapus playlist")
    print("7. Keluar")
    pilihan = input("Pilih menu: ")

    # ===== 1. Buat playlist =====
    if pilihan == "1":
        nama = input("Nama playlist: ").strip()
        if nama == "":
            print("Nama playlist tidak boleh kosong!")
        elif nama in playlist:
            print("Playlist sudah ada!")
        else:
            playlist[nama] = {}
            print("Playlist berhasil dibuat.")

    # ===== 2. Tambah lagu ke playlist =====
    elif pilihan == "2":
        nama = input("Nama playlist: ").strip()
        if nama in playlist:
            judul = input("Judul lagu: ").strip()
            penyanyi = input("Penyanyi: ").strip()
            if judul == "" or penyanyi == "":
                print("Judul dan penyanyi tidak boleh kosong!")
            elif judul in playlist[nama]:
                print("Lagu sudah ada di playlist ini!")
            else:
                playlist[nama][judul] = penyanyi
                print("Lagu berhasil ditambahkan.")
        else:
            print("Playlist tidak ditemukan!")

    # ===== 3. Tampilkan semua playlist beserta lagunya =====
    elif pilihan == "3":
        if len(playlist) == 0:
            print("Belum ada playlist.")
        else:
            for nama in playlist:
                print(f"\nPlaylist: {nama}")
                if len(playlist[nama]) == 0:
                    print("   (belum ada lagu)")
                else:
                    nomor = 1
                    for judul in playlist[nama]:
                        print(f"   {nomor}. {judul} - {playlist[nama][judul]}")
                        nomor += 1

    # ===== 4. Cari lagu =====
    elif pilihan == "4":
        cari = input("Judul lagu yang dicari: ").strip()
        ditemukan = False
        for nama in playlist:
                if cari.lower() == nama.lower():
                    print(f"Ditemukan: {nama} - {playlist[nama]}")
                    ditemukan = True
        if ditemukan == False:
            print("Lagu tidak ditemukan!")

    # ===== 5. Hapus lagu dari playlist =====
    elif pilihan == "5":
        nama = input("Nama playlist: ").strip()
        if nama in playlist:
            judul = input("Judul lagu yang dihapus: ").strip()
            if judul in playlist[nama]:
                del playlist[nama][judul]
                print("Lagu berhasil dihapus.")
            else:
                print("Lagu tidak ditemukan di playlist ini!")
        else:
            print("Playlist tidak ditemukan!")

    # ===== 6. Hapus playlist =====
    elif pilihan == "6":
        nama = input("Nama playlist yang dihapus: ").strip()
        if nama in playlist:
            del playlist[nama]
            print("Playlist berhasil dihapus.")
        else:
            print("Playlist tidak ditemukan!")

    elif pilihan != "7":
        print("Menu tidak valid!")

print("Terima kasih!")