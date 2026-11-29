playlists = {}

while True:
    print("\n=== MENU PENGELOLA PLAYLIST ===")
    print("1. Buat Playlist")
    print("2. Tambah Lagu ke Playlist")
    print("3. Tampilkan Semua Playlist & Lagu")
    print("4. Cari Lagu")
    print("5. Hapus Lagu dari Playlist")
    print("6. Hapus Playlist")
    print("7. Keluar")

    pilihan = input("Pilih menu (1-7): ")

    if pilihan == "1":
        nama = input("Masukkan nama playlist baru: ")  
        if nama in playlists:
            print("Playlist sudah ada.")
        elif nama == "":
            print("Nama playlist tidak boleh kosong.")
        else:
            playlists[nama] = {}
            print("Playlist berhasil dibuat.")

    elif pilihan == "2":
        nama = input("Masukkan nama playlist tujuan: ")  
        if nama in playlists:
            judul = input("Masukkan judul lagu: ")       
            penyanyi = input("Masukkan nama penyanyi: ") 
            playlists[nama][judul] = penyanyi
            print("Lagu berhasil ditambahkan ke playlist.")
        else:
            print("Playlist tidak ditemukan.")

    elif pilihan == "3":
        if not playlists:
            print("Belum ada playlist yang dibuat.")
        else:
            print("\n--- Daftar Playlist ---")
            for nama, lagu_dict in playlists.items():
                print("Playlist:", nama)
                if not lagu_dict:
                    print("   (Kosong)")
                else:
                    for judul, penyanyi in lagu_dict.items():
                        print("   -", judul, "(" + penyanyi + ")")

    elif pilihan == "4":
        cari = input("Masukkan judul lagu yang dicari: ")  
        ditemukan = False
        for nama, lagu_dict in playlists.items():
            if cari in lagu_dict:
                print("Ditemukan di playlist:", nama)
                ditemukan = True
        if not ditemukan:
            print("Lagu tidak ditemukan di playlist mana pun.")

    elif pilihan == "5":
        nama = input("Masukkan nama playlist: ")         
        if nama in playlists:
            judul = input("Masukkan judul lagu yang ingin dihapus: ")  
            if judul in playlists[nama]:
                del playlists[nama][judul]
                print("Lagu berhasil dihapus dari playlist.")
            else:
                print("Lagu tidak ada di playlist tersebut.")
        else:
            print("Playlist tidak ditemukan.")

    elif pilihan == "6":
        nama = input("Masukkan nama playlist yang ingin dihapus: ")  
        if nama in playlists:
            del playlists[nama]
            print("Playlist berhasil dihapus.")
        else:
            print("Playlist tidak ditemukan.")

    elif pilihan == "7":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid, silakan pilih 1-7.")