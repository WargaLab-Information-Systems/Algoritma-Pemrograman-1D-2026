playlist = {}

while True:
   
    menu = input("Pilih menu: ").strip()

    if menu == "1":
        nama = input("Nama playlist: ").strip()
        if nama and nama not in playlist:
            playlist[nama] = {}
            print("Playlist dibuat.")
        else:
            print("Nama kosong atau playlist sudah ada.")
    elif menu == "2":
        nama = input("Nama playlist: ").strip()
        judul = input("Judul lagu: ").strip()
        penyanyi = input("Penyanyi: ").strip()
        try:
            playlist[nama][judul] = penyanyi
            print("Lagu ditambahkan.")
        except KeyError:
            print("Playlist tidak ditemukan.")
    elif menu == "3":
        if not playlist:
            print("Belum ada playlist.")
        for nama, lagu in playlist.items():
            print(f"\n{nama}:")
            for judul, penyanyi in lagu.items():
                print(f"  - {judul} ({penyanyi})")
    elif menu == "4":
        kata = input("Cari judul: ").strip().lower()
        hasil = [(n, j, p) for n, l in playlist.items() for j, p in l.items() if kata in j.lower()]
        for n, j, p in hasil:
            print(f"{j} - {p} (playlist {n})")
        if not hasil:
            print("Lagu tidak ditemukan.")
    elif menu in ("5", "6"):
        nama = input("Nama playlist: ").strip()
        try:
            if menu == "5":
                del playlist[nama][input("Judul lagu: ").strip()]
                print("Lagu dihapus.")
            else:
                del playlist[nama]
                print("Playlist dihapus.")
        except KeyError:
            print("Playlist atau lagu tidak ditemukan.")
    elif menu == "0":
        break
    else:
        print("Menu tidak valid.")