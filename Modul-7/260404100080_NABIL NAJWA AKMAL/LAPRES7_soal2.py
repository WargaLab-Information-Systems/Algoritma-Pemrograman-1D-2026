playlist = {}

while True:
    print("\n=== PENGELOLA PLAYLIST ===")
    print("1. Buat playlist")
    print("2. Tambah lagu")
    print("3. Tampilkan semua playlist")
    print("4. Cari lagu")
    print("5. Hapus lagu")
    print("6. Hapus playlist")
    print("7. Keluar")
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nama = input("Nama playlist: ")
        if nama in playlist:
            print("Playlist sudah ada")
        else:
            playlist[nama] = {}
            print("Playlist", nama, "dibuat")
    elif pilihan == "2":
        nama = input("Nama playlist: ")
        judul = input("Judul lagu: ")
        penyanyi = input("Penyanyi: ")
        try:
            playlist[nama][judul] = penyanyi
            print(judul, "ditambahkan ke", nama)
        except KeyError:
            print("Playlist tidak ditemukan")
    elif pilihan == "3":
        if len(playlist) == 0:
            print("Belum ada playlist")
        else:
            for nama, lagu in playlist.items():
                print("Playlist:", nama)
                if len(lagu) == 0:
                    print("  (kosong)")
                for judul, penyanyi in lagu.items():
                    print("  -", judul, "oleh", penyanyi)
    elif pilihan == "4":
        cari = input("Judul lagu yang dicari: ")
        ketemu = False
        for nama, lagu in playlist.items():
            for judul, penyanyi in lagu.items():
                if cari.lower() in judul.lower():
                    print(judul, "oleh", penyanyi, "ada di playlist", nama)
                    ketemu = True
        if not ketemu:
            print("Lagu tidak ditemukan")
    elif pilihan == "5":
        nama = input("Nama playlist: ")
        judul = input("Judul lagu yang dihapus: ")
        try:
            del playlist[nama][judul]
            print(judul, "dihapus dari", nama)
        except KeyError:
            print("Playlist atau lagu tidak ditemukan")
    elif pilihan == "6":
        nama = input("Nama playlist yang dihapus: ")
        try:
            del playlist[nama]
            print("Playlist", nama, "dihapus")
        except KeyError:
            print("Playlist tidak ditemukan")
    elif pilihan == "7":
        print("Program selesai")
        break
    else:
        print("Menu tidak tersedia")
