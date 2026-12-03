# =====================================================
# PROGRAM PENGELOLA PLAYLIST MUSIK
# Menggunakan dictionary di dalam dictionary
# Struktur data:
#   playlist = {
#       "Nama Playlist": {"Judul Lagu": "Penyanyi", ...},
#       ...
#   }
# =====================================================

# [1] Dictionary utama, awalnya kosong
# >>> DICTIONARY LUAR: key = nama playlist, value = dictionary lagu
playlist = {}


# [2] Fungsi: membuat playlist baru
def buat_playlist():
    nama = input("Masukkan nama playlist: ").strip()
    if nama == "":
        print("Nama playlist tidak boleh kosong!")
    elif nama in playlist:  # cek apakah sudah ada
        print("Playlist sudah ada.")
    else:
        # >>> DICTIONARY DALAM DIBUAT: playlist baru diisi dictionary lagu kosong
        playlist[nama] = {}
        print(f"Playlist '{nama}' berhasil dibuat!")


# [3] Fungsi: menambah lagu ke playlist
def tambah_lagu():
    nama = input("Masukkan nama playlist: ").strip()
    if nama not in playlist:  # cek playlist ada atau tidak
        print("Playlist tidak ditemukan.")
        return
    judul = input("Masukkan judul lagu: ").strip()
    penyanyi = input("Masukkan nama penyanyi: ").strip()
    if judul == "" or penyanyi == "":
        print("Judul dan penyanyi tidak boleh kosong!")
        return
    # >>> DICTIONARY DALAM DIISI: playlist[nama] = dictionary dalam,
    #     lalu [judul] = penyanyi (key = judul, value = penyanyi)
    playlist[nama][judul] = penyanyi
    print(f"Lagu '{judul}' berhasil ditambahkan ke '{nama}'!")


# [4] Fungsi: menampilkan semua playlist beserta lagunya
def tampilkan_semua():
    if len(playlist) == 0:  # cek apakah ada playlist
        print("Belum ada playlist.")
        return
    # >>> DICTIONARY LUAR: nama = nama playlist, lagu = dictionary dalam
    for nama, lagu in playlist.items():
        print(f"\nPlaylist: {nama}")
        if len(lagu) == 0:
            print("  (belum ada lagu)")
        else:
            no = 1
            # >>> DICTIONARY DALAM: judul = key, penyanyi = value
            for judul, penyanyi in lagu.items():
                print(f"  {no}. {judul} - {penyanyi}")
                no += 1


# [5] Fungsi: mencari lagu di semua playlist
def cari_lagu():
    kata = input("Masukkan judul lagu yang dicari: ").strip().lower()
    ditemukan = False  # penanda apakah lagu ketemu
    for nama, lagu in playlist.items():          # >>> DICTIONARY LUAR
        for judul, penyanyi in lagu.items():     # >>> DICTIONARY DALAM
            if kata in judul.lower():  # pencarian tidak peka huruf besar/kecil
                print(f"Ditemukan: '{judul}' - {penyanyi} (playlist: {nama})")
                ditemukan = True
    if not ditemukan:
        print("Lagu tidak ditemukan.")


# [6] Fungsi: menghapus lagu dari playlist
def hapus_lagu():
    nama = input("Masukkan nama playlist: ").strip()
    if nama not in playlist:
        print("Playlist tidak ditemukan.")
        return
    judul = input("Masukkan judul lagu yang ingin dihapus: ").strip()
    if judul in playlist[nama]:  # >>> cek key di DICTIONARY DALAM
        del playlist[nama][judul]  # >>> hapus 1 lagu dari DICTIONARY DALAM
        print(f"Lagu '{judul}' berhasil dihapus dari '{nama}'.")
    else:
        print("Lagu tidak ditemukan di playlist tersebut.")


# [7] Fungsi: menghapus playlist
def hapus_playlist():
    nama = input("Masukkan nama playlist yang ingin dihapus: ").strip()
    if nama in playlist:
        # >>> hapus key di DICTIONARY LUAR (dictionary dalamnya ikut terhapus)
        del playlist[nama]
        print(f"Playlist '{nama}' berhasil dihapus.")
    else:
        print("Playlist tidak ditemukan.")


# [8] Menu utama (perulangan sampai user memilih keluar)
while True:
    print("\n===== MENU PLAYLIST MUSIK =====")
    print("1. Buat Playlist")
    print("2. Tambah Lagu")
    print("3. Tampilkan Semua Playlist")
    print("4. Cari Lagu")
    print("5. Hapus Lagu")
    print("6. Hapus Playlist")
    print("7. Keluar")

    pilihan = input("Pilih menu (1-7): ").strip()

    if pilihan == "1":
        buat_playlist()
    elif pilihan == "2":
        tambah_lagu()
    elif pilihan == "3":
        tampilkan_semua()
    elif pilihan == "4":
        cari_lagu()
    elif pilihan == "5":
        hapus_lagu()
    elif pilihan == "6":
        hapus_playlist()
    elif pilihan == "7":
        print("Program selesai. Terima kasih!")
        break  # keluar dari perulangan
    else:
        print("Pilihan tidak tersedia. Silakan coba lagi.")