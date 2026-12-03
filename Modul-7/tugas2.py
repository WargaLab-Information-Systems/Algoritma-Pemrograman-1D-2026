playlist = {}

while True:
    print('/n===pilih menu play list===')
    print('1. buat playlist')
    print('2. tampilkan lagu')
    print('3. tampilkan semua playlist')
    print('4. cari lagu')
    print('5. hapus lagu')
    print('6. hapus play list')
    print('7. keluar')

    pilihan = input('pilih menu(1-7)):').strip()

    if pilihan == "1":
        nama_playlist= input('masukan nama playlist baru:').strip()
        if nama_playlist in playlist:
            print(f'playlist"{nama_playlist}" sudah ada.')
        elif nama_playlist == '':
            print('nama playlist gak boleh kosong.')
        else:
            playlist[nama_playlist]={}

    elif pilihan == '2':
        nama_playlist=input('masukan nama playlist tujuan:').strip()
        if nama_playlist in playlist:
            judul=input('masukan judul lagu:').strip()
            penyanyi=input('masukan nama penyanyi: ').strip()
            playlist[nama_playlist][judul] = penyanyi
            print(f"lagu '{judul}' oleh {penyanyi} ditambahkan ke '{nama_playlist}',")
        else:
            print(f"playlist '{nama_playlist}' tidak ditemukan.")

    elif pilihan == "3":
        if not playlist:
            print("Belum ada playlist yang tersimpan.")
        else:
            print("\n--- DAFTAR PLAYLIST ---")
            for nama_pl, daftar_lagu in playlist.items():
                print(f"\nPlaylist: {nama_pl}")
                if not daftar_lagu:
                    print("  (Playlist masih kosong)")
                else:
                    for judul, penyanyi in daftar_lagu.items():
                        print(f"  - {judul} ({penyanyi})")

    elif pilihan == "4":
        kata_kunci = input("Masukkan judul lagu yang dicari: ").strip().lower()
        ditemukan = False
        print("\n--- HASIL PENCARIAN ---")
        for nama_pl, daftar_lagu in playlist.items():
            for judul, penyanyi in daftar_lagu.items():
                if kata_kunci in judul.lower():
                    print(f"- '{judul}' oleh {penyanyi} (ada di playlist '{nama_pl}')")
                    ditemukan = True
        if not ditemukan:
            print(f"Lagu dengan kata kunci '{kata_kunci}' tidak ditemukan di playlist mana pun.")

    elif pilihan == "5":
        nama_playlist = input("Masukkan nama playlist: ").strip()
        if nama_playlist in playlist:
            judul = input("Masukkan judul lagu yang akan dihapus: ").strip()
            if judul in playlist[nama_playlist]:
                del playlist[nama_playlist][judul]
                print(f"Lagu '{judul}' berhasil dihapus dari '{nama_playlist}'.")
            else:
                print(f"Lagu '{judul}' tidak ada di playlist '{nama_playlist}'.")
        else:
            print(f"Playlist '{nama_playlist}' tidak ditemukan.")

    elif pilihan == "6":
        nama_playlist = input("Masukkan nama playlist yang akan dihapus: ").strip()
        if nama_playlist in playlist:
            print(f"Playlist '{nama_playlist}' berhasil dihapus.")
        else:
            print(f"Playlist '{nama_playlist}' tidak ditemukan.")

    elif pilihan == "7":
        print("Terima kasih telah menggunakan program ini.")
        break

    else:
        print("Pilihan tidak valid. Silakan masukkan angka 1 sampai 7.")