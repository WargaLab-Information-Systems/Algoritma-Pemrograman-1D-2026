playlist = {}

while True:
    print("PILIH MENU YANG KAMU BUTUHKAN SESUAI URUTAN ANGKA")
    print("1. meembuat playlist")
    print("2. menambahkan lagu ke playlist")
    print("3. menampilkan playlist beserta lagunya ")
    print("4. mencari lagu")
    print("5. menghapus lagu dari playlist")
    print("6. menghapus playlist")
    print("7. SELESAI")

    try:
        menu = int(input("pilih menu: "))
    except ValueError:
        print("input menu harus berupa angka urutan! ")
        continue 

    if menu == 1 :
        nama_pl = input("tambahkan nama playlist :")
        playlist[nama_pl] = {}
        print(playlist)

    elif menu == 2:
        nama_pl = input("nama playlist yg ingin di tambahkan lagu : ")
        if nama_pl in playlist:
            lagu = input("judul lagu yg ingin dimasukkan :")
            penyanyi = input("nama penyanyi :")
            playlist[nama_pl] [lagu] = penyanyi
            print(playlist)
        else:
            print("playlist tidak ada")
            print(playlist)

    elif menu == 3:
        for nama_pl, lagu in playlist.items():
            print("playlist:", nama_pl)

            for judul in lagu.items():
                print("judul lagu:", judul)

    elif menu == 4:
        cari_lagu = input("masukkan judul lagu :")
        for nama_pl, lagu in playlist.items():
            if cari_lagu in lagu:
                print("playlist :", nama_pl, "lagu :", cari_lagu )
                break
        
        else:
            print("lagu tidak ditemukan")

    elif menu == 5:
        hapus_lagu = input("masukkan lagu yg inin di hapus :")
        for nama_pl, lagu in playlist.items():
            if hapus_lagu in lagu:
                del playlist[nama_pl][hapus_lagu]
                print("lagu berhasil dihapus")
                print(playlist[nama_pl])
                break
        else:
            print("lagu tidak ada")

    elif menu == 6:
        hapus_pl = input("masukkan playlist yang ingin di hapus :")
        if hapus_pl in playlist:
            del playlist[hapus_pl]
            print("playlist telah dihapus")
            print(playlist)
        else:
            print("playlist tidak di temukan")

    elif menu == 7:
        print(playlist)
        break

    else:
        print("MENU YANG ANDA INPUTKAN TIDAK ADA!")