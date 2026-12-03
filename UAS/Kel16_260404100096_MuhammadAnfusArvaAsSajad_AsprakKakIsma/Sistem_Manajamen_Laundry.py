#=====================================================================================================
#  
#  NAMA   : MUHAMMAD ANFUS ARVA AS SAJAD & ABDUL ALI MOHAMMADI     NIM    : 260404100096
#  MATKUL : ALGORITMA DAN DASAR PEMROGRAMAN - D                    PRODI  : SISTEM INFORMASI
#  
#=====================================================================================================
#
#                         PROJECT AKHIR : SISTEM MANAJEMEN LAUNDRY
#
#  Penanda materi di komentar:
#  [M1] aritmatika & logika    [M2] if elif else
#  [M3] looping, break, continue, pass
#  [M4] nested loop            [M5] fungsi, variabel local & global
#  [M6] list & tuple           [M7] dictionary, set, try except
#=====================================================================================================
#  DAFTAR ISI (angka di kanan = nomor baris; di VS Code tekan Ctrl+G lalu ketik nomornya)
#
#  Alur program : Main dashboard -> A Customer / B Admin / C Majukan Hari / E Review / D Keluar
#
#  PENGATURAN DAN DATA
#      Import library .................................................................. 183-190
#      Kode warna ANSI ................................................................. 195-205
#      Data layanan (nama, harga per kg, lama cuci) .................................... 210-213
#      Data nama hari, nama bulan, pecahan uang ........................................ 216-221
#      Harga Supersonic, seprai, diskon dan masa member ................................ 223-227
#      Password admin ...................................................................... 228
#      Daftar barang terlarang (set) ....................................................... 231
#      Data member, riwayat pesanan, ulasan, nomor pesanan ............................. 234-238
#      Tanggal hari ini (dari tanggal laptop) .............................................. 243
#
#  FUNGSI TAMPILAN
#      Membaca lebar terminal .......................................................... 248-250
#      Spasi supaya teks rata tengah ................................................... 253-255
#      Mencetak satu baris rata tengah ................................................. 258-261
#      Margin kiri dan pengganti print (cetak) ......................................... 267-281
#      Kotak input putih rata tengah (pengganti input) ................................. 287-376
#          Ketikan rata tengah (dipakai nama di tiket) ................................. 330-338
#          Menjalankan animasi kucing saat menunggu ketikan ............................ 340-362
#          Membaca tombol Enter, Backspace, Ctrl+C ..................................... 363-376
#      Garis pemisah selebar layar ..................................................... 379-381
#      Membersihkan layar (gambar mulai dari atas) ..................................... 384-393
#      Baris kosong pemisah ............................................................ 396-399
#      Judul bagian rata tengah ........................................................ 402-405
#      Animasi huruf muncul satu-satu .................................................. 408-420
#      Animasi loading (spinner dan progress bar) ...................................... 423-434
#      Warna isi tombol ................................................................ 442-444
#      Menampilkan tombol kartun berwarna .............................................. 447-482
#      Menampilkan papan judul 3 baris ................................................. 485-498
#      Baris struk background putih .................................................... 501-507
#      Warna status pesanan (Diambil / Belum) .......................................... 510-514
#
#  FUNGSI TANGGAL
#      Cek tahun kabisat ............................................................... 519-521
#      Jumlah hari dalam bulan ......................................................... 524-527
#      Tanggal ditambah n hari ......................................................... 530-540
#      Selisih dua tanggal (sisa hari member) .......................................... 543-548
#      Rumus nama hari dari tanggal .................................................... 551-558
#      Format tanggal (Jumat, 27 November 2026) ........................................ 561-563
#      Cek hari Minggu (toko libur) .................................................... 566-567
#
#  FUNGSI BANTU DAN HITUNG
#      Format uang (Rp30.000) .......................................................... 572-574
#      Input angka dengan validasi (try except) ........................................ 577-591
#      Pertanyaan ya / tidak ........................................................... 594-602
#      Membuat kode pesanan (LDR001) ................................................... 605-609
#      Menghitung sisa hari member ..................................................... 612-617
#      Teks dan warna status member .................................................... 620-632
#      Cek barang terlarang ............................................................ 635-637
#      Cek seprai / selimut (kena biaya) ............................................... 640-644
#      Menampilkan daftar barang bernomor .............................................. 647-655
#      Menghitung diskon berat ......................................................... 660-668
#      Menghitung jumlah seprai / selimut .............................................. 671-679
#      Menghitung tanggal cucian siap .................................................. 682-687
#      Menu pembayaran Tunai / QRIS .................................................... 690-742
#          Tampilan QRIS (nominal harus pas) ........................................... 704-734
#          Validasi uang tunai ......................................................... 735-742
#      Menampilkan kembalian per pecahan ............................................... 745-759
#      Catatan biaya seprai / selimut .................................................. 764-766
#      Menu daftar barang (tambah, sisip, hapus, urut) ................................. 769-833
#      Mencetak struk .................................................................. 838-877
#
#  A. CUSTOMER
#      Menampilkan menu customer (tombol 0 sampai 5) ................................. 1654-1680
#          Gambar menu customer ...................................................... 1657-1664
#          Pilihan menu diteruskan ke fungsi ......................................... 1666-1680
#      Bentuk kucing di menu (dipakai menu customer dan admin) ....................... 1441-1448
#      Jarak atas menu (ubah kalau kucing kepotong) ....................................... 1451
#      Menggambar menu: kucing, papan judul, tombol .................................. 1454-1509
#          Animasi kucing, hati, bintang ............................................. 1494-1509
#      0. Info dan peraturan toko .................................................... 1174-1436
#          Menggambar kartu info ..................................................... 1180-1188
#          Menggambar kucing dan gelembung ucapan .................................... 1191-1218
#          Menunggu tombol (Enter / panah) sambil animasi ............................ 1221-1294
#          Isi teks info toko (4 halaman) ............................................ 1297-1380
#              Halaman 1: layanan dan urutan perhitungan ............................. 1301-1317
#              Halaman 2: diskon berat, seprai / selimut ............................. 1319-1335
#              Halaman 3: membership dan pembayaran .................................. 1337-1351
#              Halaman 4: barang terlarang dan aturan hari ........................... 1353-1380
#          Menampilkan info per halaman (maju / mundur) .............................. 1383-1436
#      1. Pesanan baru ................................................................. 882-993
#          Pilih layanan ............................................................... 898-903
#          Pilih Supersonic ............................................................ 905-913
#          Input berat cucian .......................................................... 915-916
#          Isi daftar barang ........................................................... 918-928
#          Hitung harga dan diskon ..................................................... 930-946
#          Menampilkan rincian harga ................................................... 947-955
#          Pembayaran .................................................................. 957-963
#          Simpan ke riwayat ........................................................... 965-990
#          Cetak struk ................................................................. 992-993
#      2. Ambil cucian ................................................................ 998-1018
#      3. Daftar member (tiket VIP) .................................................. 1023-1169
#          Bentuk huruf besar untuk nama di tiket .................................... 1027-1036
#          Mengubah nama jadi tulisan besar .......................................... 1040-1052
#          Menampilkan tiket VIP member .............................................. 1055-1117
#              Susunan baris tiket ................................................... 1090-1112
#              Jarak tiket dari atas (naikkan kalau kepotong) ........................ 1113-1115
#              Tiket muncul baris demi baris ......................................... 1116-1117
#          Input nama di tengah tiket ................................................ 1120-1141
#              Kotak input di tengah tiket ........................................... 1130-1134
#              Nama digambar ulang jadi tulisan besar ................................ 1135-1141
#          Proses daftar member dan pembayaran ....................................... 1144-1169
#              Bayar biaya member .................................................... 1158-1162
#              Simpan member baru .................................................... 1163-1169
#      4. Rating dan review .......................................................... 1518-1651
#          Menghitung rata-rata bintang .............................................. 1530-1537
#          Teks bintang penuh / kosong ............................................... 1540-1542
#          Menampilkan bintang dan jumlah review di dashboard ........................ 1545-1579
#          Form beri rating dan review ............................................... 1582-1599
#          Menampilkan kartu review (tombol E) ....................................... 1602-1651
#
#  B. ADMIN
#      Login admin (3 kali kesempatan) ............................................... 1865-1875
#      Menampilkan menu admin (tombol 1 sampai 6) .................................... 1878-1908
#          Gambar menu admin ......................................................... 1881-1888
#          Pilihan menu diteruskan ke fungsi ......................................... 1890-1907
#          Layar dibersihkan, menu admin di atas lagi ..................................... 1908
#      1. Menampilkan semua riwayat pesanan .......................................... 1685-1698
#          Mencari riwayat berdasarkan nama .......................................... 1701-1709
#          Menu riwayat pesanan ...................................................... 1712-1727
#      2. Cek status member .......................................................... 1778-1787
#      3. Menampilkan tabel semua member ............................................. 1797-1845
#          Menggambar kotak tabel .................................................... 1826-1829
#          Satu kotak untuk tiap member .............................................. 1831-1845
#          Baris kotak biru tabel member ............................................. 1790-1794
#      4. Nonaktifkan member ......................................................... 1848-1860
#      5. Barang terlarang (lihat, tambah, hapus) .................................... 1732-1773
#
#  C. MAJUKAN HARI
#      Loncat n hari ke depan (tombol C) ............................................. 1913-1918
#
#  D. MAIN DASHBOARD DAN PROGRAM UTAMA
#      Menampilkan main dashboard (program jalan dari sini) .......................... 2053-2112
#          Judul pembuka ............................................................. 2056-2059
#          Loop dashboard ............................................................ 2061-2063
#          Menampilkan papan nama ......................................................... 2064
#          Menampilkan bintang rating ................................................ 2065-2066
#          Menampilkan judul dashboard dan tanggal ................................... 2067-2076
#          Menampilkan tombol A, B, C, E, D .......................................... 2077-2088
#          Input pilihan dashboard ........................................................ 2089
#          A : menu customer ......................................................... 2091-2096
#          B : login dan menu admin .................................................. 2097-2100
#          C : majukan hari .......................................................... 2101-2104
#          E : lihat review .......................................................... 2105-2107
#          D : keluar program ........................................................ 2108-2112
#      Bentuk huruf papan nama dashboard ............................................. 1924-1931
#      Mengubah teks jadi huruf blok besar ........................................... 1939-1947
#      Menggambar papan nama LAUNDRY ARVA & ALI ...................................... 1950-1997
#      Animasi kucing berkacamata di papan nama ...................................... 2000-2050
#
#  LETAK YANG SERING DIUBAH
#      Mengubah harga dan lama layanan ..................................................... 210
#      Mengubah harga Supersonic, seprai, diskon, masa member .............................. 223
#      Mengubah password admin ............................................................. 228
#      Mengubah lebar tiket VIP ........................................................... 1023
#      Mengubah isi teks tiket VIP ........................................................ 1090
#      Tiket kepotong di atas (jarak atas tiket) .......................................... 1113
#      Kucing kepotong di menu (jarak atas menu) .......................................... 1451
#      Mengubah tombol menu customer ...................................................... 1658
#      Mengubah tombol menu admin ......................................................... 1882
#      Mengubah tombol main dashboard ..................................................... 2077
#=====================================================================================================

import datetime     # hanya dipakai untuk membaca tanggal hari ini dari laptop
import os           # untuk mengaktifkan warna di terminal Windows
import shutil       # untuk membaca lebar terminal (rata tengah)
import re           # untuk membuang kode warna saat menghitung panjang teks
import random       # untuk kelap-kelip bintang
import sys          # untuk animasi ketik (cetak tanpa pindah baris)
import time         # untuk jeda animasi
import textwrap     # untuk membungkus komentar review yang panjang

os.system("")       # trik: bikin kode warna ANSI jalan di CMD / PowerShell Windows

# ===== KODE WARNA (ANSI) =====
RESET = "\033[0m"
BOLD = "\033[1m"
MERAH = "\033[91m"
HIJAU = "\033[92m"
KUNING = "\033[93m"
BIRU = "\033[94m"
CYAN = "\033[96m"
ABU = "\033[90m"
UNGU = "\033[95m"
ORANYE = "\033[38;5;214m"
PUTIH_BG = "\033[47;30m"    # background putih, teks hitam (untuk struk)

# ===== DATA GLOBAL [M5] (bisa dibaca dari semua fungsi) =====

# [M6] tuple: (nama, harga per kg, lama normal (hari), lama kalau Supersonic (hari))
layanan = (("Cuci Basah", 4000, 1, 0),
           ("Cuci Kering", 5000, 2, 1),
           ("Cuci Setrika", 7000, 3, 1),
           ("Setrika Saja", 4000, 1, 0))

# [M6] tuple lain yang isinya tetap
nama_hari = ("Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu")
nama_bulan = ("Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
              "Agustus", "September", "Oktober", "November", "Desember")
jumlah_hari_bulan = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
pecahan_uang = (100000, 50000, 20000, 10000, 5000, 2000, 1000, 500, 200, 100)
barang_berbayar = ("seprai", "sprei", "selimut")    # barang yang kena biaya tambahan

harga_supersonic = 5000     # tambahan per kg
harga_sprei = 5000          # tambahan per 1 seprai / 1 selimut
diskon_member = 10          # persen, dipotong dari TOTAL AKHIR kalau pelanggan member
harga_member = 30000        # biaya daftar member
masa_member = 30            # masa berlaku member (hari), lewat dari itu otomatis habis
password_admin = "Admin1234"   # <- GANTI PASSWORD ADMIN DI SINI (tetap, tidak bisa diubah dari program)

# [M7] set: kumpulan barang yang tidak diterima (tidak ada duplikat)
barang_terlarang = {"celana dalam", "bra", "kolor", "pakaian dalam"}

# [M7] dictionary
member = {}                 # nama -> {"daftar": tanggal daftar, "aktif": True / False}
riwayat = {}                # kode pesanan -> dictionary data pesanan
ulasan = []                 # [M6] list review: tiap isi = dictionary {nama, bintang (1-5), komen, tgl}

nomor_pesanan = 0           # counter kode pesanan (diubah pakai 'global')

# [M6] tanggal disimpan sebagai tuple (tahun, bulan, tanggal)
# tanggal diambil otomatis dari tanggal di laptop saat program dijalankan
hari_laptop = datetime.date.today()
tanggal_ini = (hari_laptop.year, hari_laptop.month, hari_laptop.day)


# ===== FUNGSI TAMPILAN : ANIMASI, TOMBOL, STRUK =====

def lebar_layar():
    # lebar terminal saat ini (kalau gagal terbaca, anggap 80 kolom)
    return shutil.get_terminal_size((80, 24)).columns


def spasi_tengah(panjang):
    # spasi di kiri supaya teks sepanjang 'panjang' huruf berada di tengah layar
    return " " * max(0, (lebar_layar() - panjang) // 2)


def cetak_tengah(teks, warna=""):
    # cetak teks rata tengah (kode warna di dalam teks tidak ikut dihitung panjangnya)
    panjang = len(re.sub(r"\033\[[0-9;]*m", "", teks))
    print(spasi_tengah(panjang) + warna + teks + RESET)


LEBAR_KONTEN = 70           # lebar "kolom" isi program, kolom ini diletakkan di tengah layar


def margin():
    # spasi kiri supaya kolom isi berada di tengah layar
    return " " * max(0, (lebar_layar() - LEBAR_KONTEN) // 2)


def cetak(*isi, end="\n"):
    # pengganti print(): sama persis, tapi tiap baris digeser ke tengah layar
    teks = " ".join(str(x) for x in isi)
    hasil = []
    for baris in teks.split("\n"):             # [M3] [M6] proses baris per baris
        if baris == "":
            hasil.append("")
        else:
            hasil.append(margin() + baris)
    print("\n".join(hasil), end=end)


LEBAR_INPUT = 40            # lebar kotak input putih (melebar sendiri kalau pertanyaannya panjang)


def tanya(pesan="", animasi=None, kiri_tetap=None, lebar_tetap=None, gaya=None, rata_tengah=False, ubah=None):
    # pengganti input(): kotak putih rata tengah, ketikan user tetap di dalam kotak.
    # input() biasa tidak bisa, jadi tombol dibaca satu per satu lalu kotaknya digambar ulang.
    # 'animasi' (opsional) = fungsi yang dipanggil tiap 0,25 detik selama menunggu ketikan (kucing bergerak).
    # 'kiri_tetap', 'lebar_tetap', 'gaya' (opsional) = taruh kotak input di posisi / ukuran / warna tertentu (misal di dalam tiket).
    # 'rata_tengah' (opsional) = ketikan tampil di tengah kotak; 'ubah' (opsional) = fungsi pengubah gaya huruf yang ditampilkan.
    bagian = pesan.split("\n")
    for baris in bagian[:-1]:                   # baris sebelum pertanyaan (kalau ada \n)
        cetak(baris)
    teks = bagian[-1]

    # cadangan: kalau bukan terminal asli (misal IDLE), pakai input() biasa
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        return input(margin() + teks)

    lebar = max(LEBAR_INPUT, len(teks) + 8)     # semua kotak sama lebar (melebar hanya kalau pertanyaan sangat panjang)
    kiri = spasi_tengah(lebar)                  # spasi kiri supaya kotak di tengah layar
    if lebar_tetap != None:
        lebar = lebar_tetap
    if kiri_tetap != None:
        kiri = " " * kiri_tetap
    if gaya == None:
        gaya = PUTIH_BG
    muat = lebar - len(teks) - 3                # jumlah huruf yang muat di kotak (ketikan lebih panjang bergeser ke kiri)
    jawab = ""

    try:
        import msvcrt                           # Windows
        windows = True
    except ImportError:
        import termios                          # Linux / Mac
        import tty
        import select
        windows = False
        fd = sys.stdin.fileno()
        lama = termios.tcgetattr(fd)
        tty.setcbreak(fd)                       # baca tombol langsung, tanpa echo bawaan terminal

    try:
        selesai = False
        n = 0                                   # nomor frame animasi
        while selesai == False:                 # [M3]
            tampil = jawab[-muat:] if len(jawab) > muat else jawab     # tampilkan ujung ketikan saja
            if rata_tengah:
                hias = ubah(tampil) if ubah != None else tampil
                isi = " " * ((lebar - len(hias)) // 2) + hias      # ketikan selalu di tengah kotak
            else:
                isi = " " + teks + tampil
            # gambar kotak putih, lalu taruh kursor tepat di ujung ketikan
            sys.stdout.write("\r" + kiri + gaya + isi.ljust(lebar) + RESET)
            sys.stdout.write("\r" + f"\033[{len(kiri) + len(isi)}C")
            sys.stdout.flush()

            while animasi != None:                       # selama menunggu: gerakkan animasi
                animasi(n)
                n += 1
                if windows:
                    if msvcrt.kbhit():
                        break
                    time.sleep(0.25)
                elif select.select([sys.stdin], [], [], 0.25)[0]:
                    break

            if windows:
                potongan = msvcrt.getwch()
                if potongan in ("\x00", "\xe0"):        # tombol panah dll: abaikan
                    msvcrt.getwch()
                    potongan = ""
            else:
                potongan = os.read(fd, 1024).decode("utf-8", errors="ignore")
                if potongan.startswith("\x1b"):          # tombol panah dll: abaikan
                    potongan = ""

            for huruf in potongan:
                if huruf == "\x03":                      # Ctrl+C
                    raise KeyboardInterrupt
                if huruf in ("\r", "\n"):                # Enter
                    selesai = True
                    break
                if huruf in ("\x7f", "\x08"):            # Backspace
                    jawab = jawab[:-1]
                elif huruf.isprintable():                # tidak ada batas panjang jawaban
                    jawab += huruf
    finally:
        if windows == False:
            termios.tcsetattr(fd, termios.TCSADRAIN, lama)   # kembalikan pengaturan terminal
        sys.stdout.write(RESET + "\n")                       # matikan putih SEBELUM pindah baris
        sys.stdout.flush()

    return jawab


def garis_penuh(warna=""):
    # garis pembatas selebar layar, dari kiri sampai kanan
    print(warna + "=" * lebar_layar() + RESET)


def layar_baru():
    # dorong tampilan lama ke atas sampai hilang dari layar (masih bisa di-scroll),
    # lalu mulai menggambar dari baris paling atas
    if sys.stdout.isatty():
        baris = shutil.get_terminal_size((80, 24)).lines
        print("\n" * baris, end="")
        sys.stdout.write("\033[H")             # kursor kembali ke pojok kiri atas
        sys.stdout.flush()
    else:
        jarak(5)


def jarak(banyak=3):
    # beberapa baris kosong supaya jarak antar menu lebih lega
    for i in range(banyak):
        print()


def judul(teks, warna=CYAN):
    # judul menu / bagian, rata tengah
    jarak(2)
    cetak_tengah(f"--- {teks} ---", warna)


def ketik(teks, warna="", jeda=0.02, tengah=False):
    # animasi mengetik: huruf dicetak satu per satu
    if tengah:
        sys.stdout.write(spasi_tengah(len(teks)))   # spasi kiri langsung muncul, tanpa animasi
    else:
        sys.stdout.write(margin())
    sys.stdout.write(warna)
    for huruf in teks:                          # [M3]
        sys.stdout.write(huruf)
        sys.stdout.flush()
        time.sleep(jeda)
    sys.stdout.write(RESET + "\n")
    sys.stdout.flush()


def loading(teks, detik=1.5):
    # animasi loading: spinner + progress bar
    putar = "|/-\\"
    langkah = 20
    for i in range(langkah + 1):
        bar = "█" * i + "░" * (langkah - i)
        persen = i * 100 // langkah
        sys.stdout.write(f"\r{margin()}{CYAN}{teks} {putar[i % 4]} [{bar}] {persen:>3}%{RESET}")
        sys.stdout.flush()
        time.sleep(detik / langkah)
    sys.stdout.write(f"\r{margin()}{HIJAU}{teks} ✔ [{'█' * langkah}] 100%{RESET}\n")
    sys.stdout.flush()


# warna isi tombol (kode 256 warna) untuk tiap warna dasar, supaya tombol terlihat "kartun"
WARNA_ISI = {HIJAU: 78, BIRU: 75, KUNING: 220, MERAH: 203, ABU: 245,
             UNGU: 177, CYAN: 87, ORANYE: 214}


def warna_isi(warna):
    # ubah warna teks (misal HIJAU) menjadi nomor warna 256 untuk isi tombol
    return WARNA_ISI.get(warna, 250)


def cetak_tombol(daftar):
    # daftar berisi tuple (huruf, teks, warna); dicetak sebaris dan rata tengah
    # tombol gaya kartun: isi berwarna penuh, ujung membulat, ada bayangan di bawah
    # kalau terminal terlalu sempit, tombol otomatis turun ke baris berikutnya
    # hasil fungsi = jumlah baris yang dicetak (dipakai untuk menghitung posisi kucing)
    lebar = 24                                  # lebar tombol
    sela = 2                                    # jarak antar tombol
    per_baris = max(1, (lebar_layar() + sela) // (lebar + sela))
    tercetak = 0

    for mulai in range(0, len(daftar), per_baris):      # [M4] nested loop: baris, lalu tombol
        baris = daftar[mulai:mulai + per_baris]
        atas = []
        tengah = []
        bawah = []
        for huruf, teks, warna in baris:        # [M6] unpacking tuple
            w = warna_isi(warna)
            fg = f"\033[38;5;{w}m"              # warna huruf = warna tombol
            bg = f"\033[48;5;{w}m"              # background = warna tombol
            lencana = f" {huruf} "              # kotak kecil putih berisi huruf / angka
            sisa = lebar - len(lencana) - 1 - len(teks)
            kiri_s = sisa // 2
            kanan_s = sisa - kiri_s
            atas.append(" " + fg + "▄" * (lebar - 2) + RESET + " ")
            tengah.append(bg + " " * kiri_s
                          + "\033[48;5;231;38;5;16;1m" + lencana
                          + bg + "\033[38;5;16;1m" + " " + teks + " " * kanan_s + RESET)
            bawah.append(" " + "\033[48;5;238m" + fg + "▀" * (lebar - 2) + RESET + " ")
        total = len(baris) * lebar + (len(baris) - 1) * sela
        kiri = spasi_tengah(total)
        pemisah = " " * sela
        print(kiri + pemisah.join(atas))
        print(kiri + pemisah.join(tengah))
        print(kiri + pemisah.join(bawah))
        tercetak += 3
    return tercetak


def papan_judul(teks, warna=CYAN):
    # papan judul gaya kartun (3 baris), rata tengah; hasil = 3 (jumlah baris)
    w = warna_isi(warna)
    fg = f"\033[38;5;{w}m"
    bg = f"\033[48;5;{w}m"
    isi = f"✦  {teks}  ✦"
    lebar = max(36, len(isi) + 8)
    sisa = lebar - len(isi)
    kiri_s = sisa // 2
    kiri = spasi_tengah(lebar)
    print(kiri + " " + fg + "▄" * (lebar - 2) + RESET)
    print(kiri + bg + " " * kiri_s + "\033[38;5;16;1m" + isi + " " * (sisa - kiri_s) + RESET)
    print(kiri + " " + "\033[48;5;238m" + fg + "▀" * (lebar - 2) + RESET)
    return 3


def baris_struk(teks=""):
    # satu baris struk: background putih, teks hitam, lebar tetap
    print(spasi_tengah(42) + PUTIH_BG + (" " + teks).ljust(42) + RESET)


def garis_struk(karakter):
    baris_struk(karakter * 40)


def warna_status(status):
    # status pesanan: hijau kalau sudah diambil, merah kalau belum
    if status == "Diambil":
        return HIJAU + status + RESET
    return MERAH + status + RESET


# ===== FUNGSI TANGGAL [M1] [M6] =====

def kabisat(tahun):
    # [M1] operator logika and, or
    return (tahun % 4 == 0 and tahun % 100 != 0) or tahun % 400 == 0


def hari_dalam_bulan(bulan, tahun):
    if bulan == 2 and kabisat(tahun):
        return 29
    return jumlah_hari_bulan[bulan - 1]


def tambah_hari(tgl, n):
    tahun, bulan, tanggal = tgl                 # [M6] unpacking tuple
    for i in range(n):
        tanggal += 1
        if tanggal > hari_dalam_bulan(bulan, tahun):
            tanggal = 1
            bulan += 1
            if bulan > 12:
                bulan = 1
                tahun += 1
    return (tahun, bulan, tanggal)


def selisih_hari(awal, akhir):
    jumlah = 0
    while awal < akhir:                         # [M3] tuple dibandingkan: tahun dulu, lalu bulan, lalu tanggal
        awal = tambah_hari(awal, 1)
        jumlah += 1
    return jumlah                               # 0 kalau akhir sudah lewat


def indeks_hari(tgl):
    # rumus menghitung nama hari dari tanggal (tanpa import)
    tahun, bulan, tanggal = tgl
    t = (0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4)
    if bulan < 3:
        tahun -= 1
    w = (tahun + tahun // 4 - tahun // 100 + tahun // 400 + t[bulan - 1] + tanggal) % 7   # [M1]
    return (w + 6) % 7                          # 0 = Senin ... 6 = Minggu


def format_tanggal(tgl):
    tahun, bulan, tanggal = tgl
    return f"{nama_hari[indeks_hari(tgl)]}, {tanggal} {nama_bulan[bulan - 1]} {tahun}"


def is_minggu(tgl):
    return indeks_hari(tgl) == 6


# ===== FUNGSI BANTU =====

def format_rp(angka):
    # [M5] angka dan teks di sini local, hanya hidup di dalam fungsi ini
    return "Rp" + f"{angka:,}".replace(",", ".")


def input_angka(pesan, bulat, minimal, maksimal):
    # [M3] while True + [M7] try except: ulangi terus sampai input valid
    while True:
        try:
            if bulat:
                nilai = int(tanya(pesan))
            else:
                nilai = float(tanya(pesan))
            # [M1] operator logika or
            if nilai < minimal or nilai > maksimal:
                cetak_tengah(f"{MERAH}Masukkan angka {minimal} sampai {maksimal}!{RESET}")
                continue            # [M3] lewati sisa loop, minta input lagi
            return nilai
        except ValueError:
            cetak_tengah(f"{MERAH}Input harus berupa angka!{RESET}")


def konfirmasi(pertanyaan):
    # dipakai sebelum menghapus sesuatu dan untuk pertanyaan ya/tidak
    while True:
        jawab = tanya(f"{pertanyaan} (y/n): ").strip().lower()
        if jawab == "y":
            return True
        if jawab == "n":
            return False
        cetak_tengah(f"{MERAH}Jawab dengan y atau n!{RESET}")


def buat_kode():
    # [M5] tanpa kata 'global', nomor_pesanan dianggap variabel local baru -> error
    global nomor_pesanan
    nomor_pesanan += 1
    return f"LDR{nomor_pesanan:03d}"


def sisa_hari_member(nama):
    data = member.get(nama)                     # [M7] get() -> None kalau key tidak ada
    if data == None or data["aktif"] == False:
        return 0
    batas = tambah_hari(data["daftar"], masa_member)
    return selisih_hari(tanggal_ini, batas)     # 0 = sudah habis / dinonaktifkan / bukan member


def status_member_data(nama):
    # hasil: (teks status, warna). hijau kalau aktif, merah kalau habis / dinonaktifkan
    if member[nama]["aktif"] == False:
        return ("Dinonaktifkan admin", MERAH)
    sisa = sisa_hari_member(nama)
    if sisa > 0:
        return (f"Aktif ({sisa} hari lagi)", HIJAU)
    return ("Habis", MERAH)


def status_member(nama):
    teks, warna = status_member_data(nama)      # [M6] unpacking tuple
    return warna + teks + RESET


def barang_boleh(nama_barang):
    # [M7] cek keanggotaan set
    return nama_barang not in barang_terlarang


def barang_berbayar_cek(nama_barang):
    for kata in barang_berbayar:                # [M6] loop di atas tuple
        if kata in nama_barang:
            return True
    return False


def tampil_daftar(daftar):
    if len(daftar) == 0:
        cetak("   (daftar barang masih kosong)")
    else:
        for i in range(len(daftar)):
            if barang_berbayar_cek(daftar[i]):
                cetak(f"   {i + 1}. {daftar[i]}  {KUNING}(+{format_rp(harga_sprei)}){RESET}")
            else:
                cetak(f"   {i + 1}. {daftar[i]}")


# ===== FUNGSI PERHITUNGAN [M1] [M2] =====

def hitung_diskon(berat):
    # diskon berat: mulai 6 kg = 5%, tiap naik 1 kg naik 5%
    persen = 0
    if berat >= 6:
        persen = (int(berat) - 5) * 5
    # batas maksimal diskon berat 30%
    if persen > 30:
        persen = 30
    return persen


def hitung_sprei(daftar):
    # [M4] nested loop: tiap barang dicek terhadap tiap kata seprai/selimut
    jumlah = 0
    for barang in daftar:
        for kata in barang_berbayar:
            if kata in barang:
                jumlah += 1
                break                           # [M3] satu barang cukup dihitung sekali
    return jumlah


def hitung_tanggal_siap(tgl_masuk, lama):
    tgl_siap = tambah_hari(tgl_masuk, lama)
    # kalau jatuh di hari Minggu (libur) -> ditunda ke Senin
    if is_minggu(tgl_siap):
        tgl_siap = tambah_hari(tgl_siap, 1)
    return tgl_siap


def bayar(total):
    # hasil: (uang, metode), atau None kalau dibatalkan
    cetak("\nMetode pembayaran:")
    cetak("1. Tunai")
    cetak("2. QRIS (nominal harus pas)")
    cetak("(ketik Batal untuk membatalkan)")
    while True:
        metode = tanya("Pilih metode (1/2): ").strip()
        if metode.lower() == "batal":
            return None
        if metode == "1" or metode == "2":
            break
        cetak_tengah(f"{MERAH}Pilih 1 atau 2!{RESET}")

    if metode == "2":
        judul("PEMBAYARAN QRIS")
        cetak(f"Total yang harus dibayar: {format_rp(total)} (harus pas)")

    while True:
        if metode == "1":
            teks = tanya("Uang tunai (ketik Batal untuk membatalkan): ")
        else:
            teks = tanya("Nominal QRIS (ketik Batal untuk membatalkan): ")
        if teks.strip().lower() == "batal":
            return None
        # titik, koma, spasi, dan 'Rp' dianggap hiasan, jadi dibuang dulu
        # supaya 100000, 100.000, 100,000, dan Rp100.000 sama-sama bisa
        teks = teks.lower().replace("rp", "").replace(".", "").replace(",", "").replace(" ", "")
        try:                                    # [M7]
            uang = int(teks)
        except ValueError:
            cetak_tengah(f"{MERAH}Input harus berupa angka! (contoh: 100000 atau 100.000){RESET}")
            continue
        if uang < 0:
            cetak_tengah(f"{MERAH}Nominal tidak boleh negatif!{RESET}")
            continue
        if uang == 0:
            cetak_tengah(f"{MERAH}Nominal tidak boleh 0!{RESET}")
            continue
        if metode == "2":
            if uang != total:
                cetak_tengah(f"{MERAH}Pembayaran QRIS harus pas {format_rp(total)}!{RESET}")
                continue
            loading("Memproses pembayaran QRIS", 1.2)
            return (uang, "QRIS")
        if uang % 100 != 0:
            cetak_tengah(f"{MERAH}Uang harus kelipatan Rp100!{RESET}")
            continue
        if uang < total:
            cetak_tengah(f"{MERAH}Uang kurang {format_rp(total - uang)}!{RESET}")
            continue
        loading("Memproses pembayaran", 1.0)
        return (uang, "Tunai")


def tampil_kembalian(kembalian, struk=False):
    # struk=True -> dicetak dengan background putih (dipakai di struk)
    baris = [f"Kembalian     : {format_rp(kembalian)}"]
    sisa = kembalian
    # [M6] loop di atas tuple pecahan, dari yang terbesar
    for pecahan in pecahan_uang:
        jumlah = sisa // pecahan        # [M1] pembagian bulat
        if jumlah > 0:
            baris.append(f"            {jumlah} x {format_rp(pecahan)}")
            sisa = sisa % pecahan       # [M1] sisa bagi
    for teks in baris:
        if struk:
            baris_struk(teks)
        else:
            cetak(teks)


# ===== INPUT BARANG [M6] list: append, insert, remove, sort =====

def catatan_sprei():
    cetak(f"   {KUNING}CATATAN: ada biaya tambahan {format_rp(harga_sprei)} per seprai atau selimut.{RESET}")
    cetak("   Masih ingin menambahkannya? Kalau tidak, hapus lewat menu no. 3 (Hapus barang).")


def input_barang():
    daftar = []                         # list kosong
    while True:                         # [M3]
        judul("DAFTAR BARANG")
        cetak("1. Tambah barang (boleh banyak, pisah koma)")
        cetak("2. Sisipkan barang di posisi tertentu")
        cetak("3. Hapus barang berdasarkan nama")
        cetak("4. Urutkan A-Z")
        cetak("5. Lihat daftar")
        cetak("6. Selesai")
        pilihan = tanya("Pilih: ").strip()

        if pilihan == "1":
            masukan = tanya("Nama barang: ").lower()
            calon = masukan.split(",")
            for barang in calon:
                barang = barang.strip()
                if barang == "":
                    continue                                        # [M3]
                if barang_boleh(barang) == False:
                    cetak_tengah(f"{MERAH}'{barang}' tidak diterima (barang terlarang)!{RESET}")
                    continue
                daftar.append(barang)                               # [M6] tambah di belakang
                cetak_tengah(f"{HIJAU}'{barang}' ditambahkan.{RESET}")
                if barang_berbayar_cek(barang):
                    catatan_sprei()

        elif pilihan == "2":
            barang = tanya("Nama barang: ").lower().strip()
            if barang == "":
                cetak_tengah(f"{MERAH}Nama barang tidak boleh kosong!{RESET}")
            elif barang_boleh(barang) == False:
                cetak_tengah(f"{MERAH}'{barang}' tidak diterima (barang terlarang)!{RESET}")
            else:
                posisi = input_angka(f"Posisi (1-{len(daftar) + 1}): ", True, 1, len(daftar) + 1)
                daftar.insert(posisi - 1, barang)                   # [M6] sisip
                cetak_tengah(f"{HIJAU}'{barang}' disisipkan di posisi {posisi}.{RESET}")
                if barang_berbayar_cek(barang):
                    catatan_sprei()

        elif pilihan == "3":
            barang = tanya("Nama barang yang dihapus: ").lower().strip()
            if barang in daftar:
                if konfirmasi(f"Yakin ingin menghapus '{barang}' dari daftar?"):
                    daftar.remove(barang)                           # [M6] hapus by nama
                    cetak_tengah(f"{HIJAU}'{barang}' dihapus.{RESET}")
                else:
                    cetak_tengah("Penghapusan dibatalkan.")
            else:
                cetak_tengah(f"{MERAH}Barang tidak ada di daftar!{RESET}")

        elif pilihan == "4":
            daftar.sort()                                           # [M6]
            cetak_tengah(f"{HIJAU}Daftar sudah diurutkan.{RESET}")

        elif pilihan == "5":
            tampil_daftar(daftar)

        elif pilihan == "6":
            break                                                   # [M3] keluar dari loop

        else:
            cetak_tengah(f"{MERAH}Menu tidak valid!{RESET}")

    return daftar


# ===== STRUK (background putih, teks hitam) =====

def cetak_struk(kode, data, uang, kembalian):
    cetak()
    garis_struk("=")
    baris_struk("            STRUK LAUNDRY")
    garis_struk("=")
    baris_struk(f"Kode       : {kode}")

    teks_nama = f"Pelanggan  : {data['nama']}"
    if data["is_member"]:
        teks_nama += " (Member)"
    baris_struk(teks_nama)

    teks_layanan = f"Layanan    : {data['layanan']}"
    if data["supersonic"]:
        teks_layanan += " (Supersonic)"
    baris_struk(teks_layanan)

    baris_struk(f"Berat      : {data['berat']} kg")
    baris_struk("Barang     :")
    # [M7] set menghilangkan duplikat, [M6] count menghitung jumlahnya
    for barang in sorted(set(data["barang"])):
        baris_struk(f"   - {barang} x{data['barang'].count(barang)}")
    garis_struk("-")
    baris_struk(f"Subtotal cuci : {format_rp(data['subtotal'])}")
    baris_struk(f"Diskon berat  : {data['diskon']}% (-{format_rp(data['potongan'])})")
    baris_struk(f"Seprai/selimut: {data['jumlah_sprei']} x {format_rp(harga_sprei)} = {format_rp(data['biaya_sprei'])}")
    if data["is_member"]:
        baris_struk(f"Jumlah        : {format_rp(data['jumlah'])}")
        baris_struk(f"Diskon member : {diskon_member}% (-{format_rp(data['potongan_member'])})")
    baris_struk(f"TOTAL         : {format_rp(data['total'])}")
    baris_struk(f"Metode bayar  : {data['metode']}")
    baris_struk(f"Bayar         : {format_rp(uang)}")
    if data["metode"] == "Tunai":
        tampil_kembalian(kembalian, True)
    else:
        baris_struk("Kembalian     : - (QRIS dibayar pas)")
    garis_struk("-")
    baris_struk(f"Masuk      : {format_tanggal(data['tgl_masuk'])}")
    baris_struk(f"Siap/Ambil : {format_tanggal(data['tgl_siap'])}")
    garis_struk("=")


# ===== CUSTOMER 1 : PESANAN BARU =====

def pesanan_baru():
    layar_baru()
    judul("PESANAN BARU")
    nama = tanya("Nama pelanggan: ").strip().title()
    if nama == "":
        cetak_tengah(f"{MERAH}Nama tidak boleh kosong!{RESET}")
        return

    is_member = sisa_hari_member(nama) > 0      # member hanya aktif selama masa berlaku
    if is_member:
        cetak_tengah(f"{HIJAU}Member aktif ({sisa_hari_member(nama)} hari lagi)! Diskon member {diskon_member}% di akhir.{RESET}")
    elif nama in member:
        cetak_tengah(f"{MERAH}Keanggotaan kamu sudah tidak aktif (habis/dinonaktifkan). Daftar ulang di menu Customer untuk diskon member.{RESET}")
    else:
        cetak_tengah(f"(Belum member? Daftar di menu Customer, {format_rp(harga_member)} untuk {masa_member} hari.)")

    # ----- pilih layanan -----
    cetak("\nPilih layanan:")
    for i in range(len(layanan)):
        cetak(f"{i + 1}. {layanan[i][0]} - {format_rp(layanan[i][1])}/kg ({layanan[i][2]} hari)")
    pilih = input_angka(f"Pilihan (1-{len(layanan)}): ", True, 1, len(layanan))
    nama_layanan, harga_kg, lama, lama_super = layanan[pilih - 1]   # [M6] unpacking tuple

    # ----- supersonic (semua layanan) -----
    supersonic = False
    cetak_tengah(f"Supersonic = cucian selesai lebih cepat (+{format_rp(harga_supersonic)}/kg)")
    if konfirmasi("Pakai Supersonic?"):
        supersonic = True
        harga_kg = harga_kg + harga_supersonic
        lama = lama_super               # 0 = hari yang sama, 1 = besok
    else:
        pass                            # [M3] tanpa Supersonic, harga dan lama tetap normal

    # ----- berat -----
    berat = input_angka("Berat cucian (kg): ", False, 0.1, 100)

    # ----- barang -----
    daftar_barang = input_barang()
    if len(daftar_barang) == 0:
        cetak_tengah(f"{MERAH}Daftar barang kosong, pesanan dibatalkan.{RESET}")
        return

    # [M7] operasi set: cek sekali lagi tidak ada barang terlarang yang lolos
    bermasalah = set(daftar_barang) & barang_terlarang
    if len(bermasalah) > 0:
        cetak(f"{MERAH}Ada barang terlarang:{RESET}", bermasalah)
        return

    # ----- hitung harga -----
    # urutan: (1) harga cuci -> (2) diskon berat -> (3) tambah seprai/selimut -> (4) diskon member di akhir
    jumlah_sprei = hitung_sprei(daftar_barang)
    biaya_sprei = jumlah_sprei * harga_sprei
    subtotal = int(berat * harga_kg)
    persen = hitung_diskon(berat)
    potongan = subtotal * persen // 100
    jumlah = subtotal - potongan + biaya_sprei  # jumlah sebelum diskon member

    potongan_member = 0
    if is_member:
        potongan_member = jumlah * diskon_member // 100

    total = jumlah - potongan_member
    total = total - (total % 100)               # dibulatkan ke bawah (kelipatan 100)

    loading("Menghitung rincian", 0.8)
    judul("RINCIAN")
    cetak(f"Layanan       : {nama_layanan}")
    cetak(f"Subtotal cuci : {format_rp(subtotal)}")
    cetak(f"Diskon berat  : {persen}% (-{format_rp(potongan)})")
    cetak(f"Seprai/selimut: {jumlah_sprei} x {format_rp(harga_sprei)} = {format_rp(biaya_sprei)}")
    if is_member:
        cetak(f"Jumlah        : {format_rp(jumlah)}")
        cetak(f"Diskon member : {diskon_member}% (-{format_rp(potongan_member)})")
    cetak(f"{BOLD}TOTAL         : {format_rp(total)}{RESET}")

    # ----- bayar -----
    hasil_bayar = bayar(total)
    if hasil_bayar == None:
        cetak_tengah(f"{MERAH}Pesanan dibatalkan.{RESET}")
        return
    uang, metode = hasil_bayar                  # [M6] unpacking tuple
    kembalian = uang - total

    # ----- simpan ke riwayat -----
    kode = buat_kode()
    tgl_siap = hitung_tanggal_siap(tanggal_ini, lama)

    # [M7] dictionary di dalam dictionary
    riwayat[kode] = {
        "nama": nama,
        "is_member": is_member,
        "layanan": nama_layanan,
        "supersonic": supersonic,
        "berat": berat,
        "barang": daftar_barang,
        "jumlah_sprei": jumlah_sprei,
        "subtotal": subtotal,
        "diskon": persen,
        "potongan": potongan,
        "biaya_sprei": biaya_sprei,
        "jumlah": jumlah,
        "potongan_member": potongan_member,
        "total": total,
        "metode": metode,
        "tgl_masuk": tanggal_ini,
        "tgl_siap": tgl_siap,
        "tgl_ambil": None,
        "status": "Belum Diambil"
    }

    loading("Mencetak struk", 1.0)
    cetak_struk(kode, riwayat[kode], uang, kembalian)


# ===== CUSTOMER 2 : AMBIL CUCIAN =====

def ambil_cucian():
    layar_baru()
    judul("AMBIL CUCIAN")
    cetak(f"Hari ini: {format_tanggal(tanggal_ini)}")
    kode = tanya("Kode pesanan: ").strip().upper()

    try:
        data = riwayat[kode]                    # [M7] KeyError kalau kode tidak ada
    except KeyError:
        cetak_tengah(f"{MERAH}Kode pesanan tidak ditemukan!{RESET}")
        return

    # [M2] pengecekan berurutan
    if data["status"] == "Diambil":
        cetak_tengah(f"{KUNING}Cucian ini sudah diambil sebelumnya.{RESET}")
    elif tanggal_ini < data["tgl_siap"]:
        cetak_tengah(f"{MERAH}Cucian belum selesai. Siap pada {format_tanggal(data['tgl_siap'])}.{RESET}")
    else:
        data["status"] = "Diambil"
        data["tgl_ambil"] = tanggal_ini
        cetak_tengah(f"{HIJAU}Cucian {data['nama']} berhasil diambil. Terima kasih!{RESET}")


# ===== CUSTOMER 3 : DAFTAR MEMBER (tiket VIP) =====

LEBAR_TIKET = 60            # lebar isi tiket (di antara dua garis tegak)


# huruf besar 3 baris dari karakter garis kotak (box drawing), supaya tampil sama di font terminal apa pun
FONT_TIKET = {
    "A": ("╔═╗", "╠═╣", "╩ ╩"), "B": ("╔╗ ", "╠╩╗", "╚═╝"), "C": ("╔═╗", "║  ", "╚═╝"),
    "D": ("╔╦╗", "║║ ", "═╩╝"), "E": ("╔═╗", "║╣ ", "╚═╝"), "F": ("╔═╗", "╠╣ ", "╚  "),
    "G": ("╔═╗", "║ ╦", "╚═╝"), "H": ("╦ ╦", "╠═╣", "╩ ╩"), "I": ("╦", "║", "╩"),
    "J": ("  ╦", "  ║", "╚═╝"), "K": ("╦╔═", "╠╩╗", "╩ ╩"), "L": ("╦  ", "║  ", "╩═╝"),
    "M": ("╔╦╗", "║║║", "╩ ╩"), "N": ("╔╗╔", "║║║", "╝╚╝"), "O": ("╔═╗", "║ ║", "╚═╝"),
    "P": ("╔═╗", "╠═╝", "╩  "), "Q": ("╔═╗", "║ ║", "╚═╬"), "R": ("╦═╗", "╠╦╝", "╩╚═"),
    "S": ("╔═╗", "╚═╗", "╚═╝"), "T": ("╔╦╗", " ║ ", " ╩ "), "U": ("╦ ╦", "║ ║", "╚═╝"),
    "V": ("╦  ╦", "╚╗╔╝", " ╚╝ "), "W": ("╦ ╦", "║║║", "╚╩╝"), "X": ("╚╗╔╝", " ╠╣ ", "╔╝╚╗"),
    "Y": ("╦ ╦", "╚╦╝", " ╩ "), "Z": ("╔═╗", " ╔╝", "╚═╝"), " ": ("   ", "   ", "   "),
}


def huruf_nama_tiket(teks):
    # ubah nama jadi tulisan besar 3 baris. hasil = list 3 string (tiap baris sama panjang)
    baris3 = ["", "", ""]
    for h in teks.upper():
        pola = FONT_TIKET.get(h, ("   ", " " + h + " ", "   "))   # karakter lain (angka, titik) tampil biasa
        lebar_h = max(len(x) for x in pola)
        for i in range(3):
            baris3[i] += pola[i].ljust(lebar_h) + " "
    baris3 = [x.rstrip() for x in baris3]
    lebar_maks = max(len(x) for x in baris3)
    if lebar_maks > LEBAR_TIKET - 4:                # kepanjangan: pakai satu baris biasa
        return ["", teks.upper()[:LEBAR_TIKET - 4], ""]
    return [x.ljust(lebar_maks) for x in baris3]


def tiket_member():
    # gambar tiket VIP. hasil = (nomor baris tempat nama, jumlah baris tiket, spasi kiri tiket)
    # atau None kalau layar terlalu sempit
    w = LEBAR_TIKET
    if lebar_layar() < w + 4:
        return None
    BG = "\033[48;5;233m"                      # isi tiket hitam
    EMAS = "\033[38;5;220m"
    EMAS_TUA = "\033[38;5;178m"
    REDUP = "\033[38;5;245m"
    TERANG = "\033[38;5;255m"
    tebal = "\033[1m"
    biasa = "\033[22m"
    kiri = spasi_tengah(w + 2)

    def panjang(teks):
        return len(re.sub(r"\033\[[0-9;]*m", "", teks))

    def baris(teks=""):
        # satu baris tiket, isinya rata tengah
        sisa = w - panjang(teks)
        kiri_s = sisa // 2
        return kiri + BG + EMAS_TUA + "║" + " " * kiri_s + teks + BG + " " * (sisa - kiri_s) + EMAS_TUA + "║" + RESET

    def baris_kiri(teks):
        sisa = w - panjang(teks)
        return kiri + BG + EMAS_TUA + "║" + teks + BG + " " * sisa + EMAS_TUA + "║" + RESET

    pola = random.Random(7)                     # kode batang acak tapi selalu sama
    kode = "".join(pola.choice("█▌▎█▍▏█▊ █▌ ▎") for i in range(44))

    info = (EMAS + tebal + "BERLAKU " + str(masa_member) + " HARI" + biasa + REDUP + "   ✦   "
            + EMAS + tebal + "DISKON " + str(diskon_member) + "%" + biasa + REDUP + "   ✦   "
            + EMAS + tebal + format_rp(harga_member) + biasa)

    isi = [
        kiri + EMAS_TUA + "╔" + "═" * w + "╗" + RESET,
        baris(),
        baris(EMAS + "✦ ✧ ✦" + REDUP + "   ─────────   " + EMAS + "✦ ✧ ✦"),
        baris(EMAS + tebal + "LAUNDRY  ARVA & ALI" + biasa),
        baris(TERANG + tebal + "V I P   M E M B E R" + biasa),
        baris(REDUP + "kartu keanggotaan eksklusif"),
        baris(),
        kiri + EMAS_TUA + BG + "╟" + "┄" * w + "╢" + RESET,
        baris(REDUP + "─  A T A S   N A M A  ─"),
        None,                                   # <- baris tempat nama diketik (tulisan besar memakai 3 baris dari sini)
        baris(),
        baris(),
        baris(),
        kiri + EMAS_TUA + BG + "╟" + "┄" * w + "╢" + RESET,
        baris(info),
        baris(),
        baris(REDUP + kode),
        baris(REDUP + "N O .  " + str(900100 + len(member) + 1) + "   ·   " + format_tanggal(tanggal_ini)),
        kiri + EMAS_TUA + "╚" + "═" * w + "╝" + RESET,
    ]
    nomor_nama = isi.index(None)
    isi[nomor_nama] = baris_kiri("")            # kosong dulu, nanti diisi kotak input
    jarak(4)                                    # turunkan tiket sedikit supaya bagian atas tidak terpotong
    for b in isi:
        print(b)
        time.sleep(0.04)                        # tiket muncul baris demi baris
    return (nomor_nama, len(isi), len(kiri), baris, EMAS, tebal, biasa)


def tanya_nama_tiket():
    # minta nama langsung DI DALAM tiket. kalau layar sempit / bukan terminal asli: kotak biasa
    hasil = tiket_member()
    if hasil == None or not (sys.stdin.isatty() and sys.stdout.isatty()):
        return tanya("Nama: ").strip().title()
    nomor, tinggi, kiri, baris, EMAS, tebal, biasa = hasil
    lebar_kotak = LEBAR_TIKET - 10              # kotak input di tengah tiket (kiri-kanan sama)
    naik = tinggi - nomor                       # dari bawah tiket naik ke baris nama
    sys.stdout.write(f"\033[{naik}A\r")
    sys.stdout.flush()
    nama = tanya("", None, kiri + 1 + 5, lebar_kotak, "\033[48;5;236m" + EMAS + tebal,
                 True, lambda t: " ".join(t.upper())).strip().title()
    # gambar ulang baris nama supaya tampil rapi (tanpa kotak abu-abu), lalu turun ke bawah tiket
    tampil = nama[:LEBAR_TIKET - 12] if nama != "" else "..."
    sys.stdout.write("\033[1A\r")                # naik ke baris nama, tulis ulang jadi tulisan besar
    for potongan in huruf_nama_tiket(tampil):
        sys.stdout.write(baris(EMAS + tebal + potongan + biasa) + "\n")
    turun = tinggi - nomor - 3                  # lalu turun ke bawah tiket
    if turun > 0:
        sys.stdout.write(f"\033[{turun}B\r")
    sys.stdout.flush()
    return nama


def daftar_member():
    layar_baru()
    nama = tanya_nama_tiket()
    if nama == "":
        cetak_tengah(f"{MERAH}Nama tidak boleh kosong!{RESET}")
        return

    sisa = sisa_hari_member(nama)
    if sisa > 0:
        cetak_tengah(f"{HIJAU}{nama} masih member aktif ({sisa} hari lagi).{RESET}")
        return
    if nama in member:
        cetak_tengah("Keanggotaan sebelumnya sudah tidak aktif, ini pendaftaran ulang.")

    hasil_bayar = bayar(harga_member)           # pakai fungsi bayar() yang sama
    if hasil_bayar == None:
        cetak_tengah(f"{MERAH}Pendaftaran dibatalkan.{RESET}")
        return
    uang, metode = hasil_bayar
    member[nama] = {"daftar": tanggal_ini, "aktif": True}       # [M7] dictionary di dalam dictionary
    sampai = tambah_hari(tanggal_ini, masa_member - 1)
    cetak_tengah(f"{HIJAU}{nama} resmi jadi member sampai {format_tanggal(sampai)}.{RESET}")
    if metode == "Tunai":
        tampil_kembalian(uang - harga_member)
    else:
        cetak_tengah("Dibayar lewat QRIS (pas), tidak ada kembalian.")


# ===== CUSTOMER 0 : INFO & PERATURAN TOKO =====

LEBAR_KARTU = 66            # lebar kartu (kotak) di halaman info toko

# [M6] tuple: tampilan kucing. mata diganti sesuai frame (buka / kedip sebelah)
BINTANG = (KUNING + "✦", CYAN + "✧", "\033[97m*", KUNING + "·", " ", " ", " ")


def kartu(judul, baris, warna):
    # satu kartu: kotak dengan sudut membulat, judul di garis atas, isi di dalam
    kiri = spasi_tengah(LEBAR_KARTU + 2)
    print(kiri + warna + "╭─ " + BOLD + judul + RESET + warna + " " + "─" * (LEBAR_KARTU - len(judul) - 3) + "╮" + RESET)
    for teks in baris:
        isi = teks[:LEBAR_KARTU - 2].ljust(LEBAR_KARTU - 2)
        print(kiri + warna + "│" + RESET + " " + isi + " " + warna + "│" + RESET)
        time.sleep(0.03)                        # baris muncul satu per satu
    print(kiri + warna + "╰" + "─" * LEBAR_KARTU + "╯" + RESET)


def gambar_kucing(n, baris0, kol, posisi_bintang, ucapan=""):
    # gambar kepala kucing + bintang pada frame ke-n (posisi absolut di layar)
    # kalau 'ucapan' tidak kosong, kucing "berbicara" lewat gelembung di bawahnya
    mata = "o.o"
    if n % 12 in (8, 9):                        # tiap 12 frame, kucing kedip sebelah mata
        mata = "-.o"
    badan = ("/\\_/\\".center(9), f"=( {mata} )=", "> ^ <".center(9))
    keluar = "\0337"                            # simpan posisi kursor
    for i in range(len(badan)):                 # [M3]
        keluar += f"\033[{baris0 + i};{kol}H" + ORANYE + BOLD + badan[i] + RESET
    if n % 12 == 9:                             # saat kedip, muncul hati kecil
        keluar += f"\033[{baris0};{kol + 10}H" + MERAH + "♥" + RESET
    else:
        keluar += f"\033[{baris0};{kol + 10}H "
    if ucapan != "":                            # gelembung ucapan di bawah kucing
        isi_b = " " + ucapan + " "
        lebar_b = len(isi_b) + 2
        kiri_b = max(1, kol - 9)
        ekor = kol + 4 - kiri_b                 # posisi ekor gelembung tepat di bawah kucing
        atas_b = "╭" + "─" * (ekor - 1) + "┴" + "─" * (lebar_b - ekor - 2) + "╮"
        keluar += f"\033[{baris0 + 3};{kiri_b}H" + KUNING + atas_b + RESET
        keluar += f"\033[{baris0 + 4};{kiri_b}H" + KUNING + "│" + RESET + HIJAU + BOLD + isi_b + RESET + KUNING + "│" + RESET
        keluar += f"\033[{baris0 + 5};{kiri_b}H" + KUNING + "╰" + "─" * (lebar_b - 2) + "╯" + RESET
    for baris, kolom in posisi_bintang:         # bintang berkelap-kelip acak
        keluar += f"\033[{baris};{kolom}H" + random.choice(BINTANG) + RESET
    keluar += "\0338"                           # kembalikan posisi kursor
    sys.stdout.write(keluar)
    sys.stdout.flush()


def tunggu_animasi(teks, kucing, boleh_mundur=False, panah_maju=True):
    # label putih rata tengah, lalu kucing beranimasi sampai user menekan tombol:
    #   Enter / panah kanan -> "lanjut" (panah kanan hanya kalau panah_maju=True)
    #   panah kiri          -> "mundur" (hanya kalau boleh_mundur=True)
    # kucing = (baris, kolom, posisi_bintang, ucapan) atau None kalau layar tidak muat
    sys.stdout.write(spasi_tengah(len(teks) + 2) + PUTIH_BG + " " + teks + " " + RESET)
    sys.stdout.flush()

    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        input()                                 # cadangan: bukan terminal asli
        return "lanjut"

    try:
        import msvcrt                           # Windows
        windows = True
    except ImportError:
        import termios                          # Linux / Mac
        import tty
        import select
        windows = False
        fd = sys.stdin.fileno()
        lama = termios.tcgetattr(fd)
        tty.setcbreak(fd)

    hasil = "lanjut"
    try:
        n = 0
        selesai = False
        while selesai == False:                 # [M3]
            if kucing != None:
                gambar_kucing(n, kucing[0], kucing[1], kucing[2], kucing[3])
            n += 1
            if windows:
                time.sleep(0.25)
                while msvcrt.kbhit() and selesai == False:
                    tombol = msvcrt.getwch()
                    if tombol in ("\x00", "\xe0"):          # tombol panah: kode kedua menentukan arah
                        arah = msvcrt.getwch()
                        if arah == "K" and boleh_mundur:     # panah kiri
                            hasil = "mundur"
                            selesai = True
                        elif arah == "M" and panah_maju:     # panah kanan
                            hasil = "lanjut"
                            selesai = True
                    elif tombol in ("\r", "\n"):
                        hasil = "lanjut"
                        selesai = True
            else:
                siap = select.select([sys.stdin], [], [], 0.25)[0]
                if siap:
                    tombol = os.read(fd, 1024).decode("utf-8", errors="ignore")
                    i = 0
                    while i < len(tombol) and selesai == False:
                        if tombol.startswith(("\x1b[D", "\x1bOD"), i):      # panah kiri
                            if boleh_mundur:
                                hasil = "mundur"
                                selesai = True
                            i += 3
                        elif tombol.startswith(("\x1b[C", "\x1bOC"), i):    # panah kanan
                            if panah_maju:
                                hasil = "lanjut"
                                selesai = True
                            i += 3
                        elif tombol[i] in ("\r", "\n"):                    # Enter
                            hasil = "lanjut"
                            selesai = True
                        else:
                            i += 1
    finally:
        if windows == False:
            termios.tcsetattr(fd, termios.TCSADRAIN, lama)
        sys.stdout.write("\n")
        sys.stdout.flush()
    return hasil


def susun_halaman_info():
    # hasil: list halaman, tiap halaman = list kartu (judul, isi, warna)
    # semua angka dibaca dari data global, jadi kalau harga / daftar terlarang berubah, info ikut berubah

    # --- halaman 1 : layanan + urutan perhitungan ---
    isi = [f"{'Layanan':<14}{'Harga':<13}{'Normal':<9}{'Supersonic':<12}"]
    for nama, harga, lama, lama_super in layanan:       # [M6] unpacking tuple
        if lama_super == 0:
            kapan = "hari ini"
        else:
            kapan = "besok"
        isi.append(f"{nama:<14}{format_rp(harga) + '/kg':<13}{str(lama) + ' hari':<9}{kapan:<12}")
    isi.append("")
    isi.append(f"✦ Supersonic: +{format_rp(harga_supersonic)}/kg, selesai lebih cepat (semua layanan)")
    layanan_kartu = ("LAYANAN & HARGA", isi, CYAN)

    urutan = ("URUTAN PERHITUNGAN HARGA",
              ["1) Berat x harga per kg (+ Supersonic kalau pakai)",
               "2) Dikurangi diskon berat",
               "3) Ditambah biaya seprai/selimut",
               f"4) Member: dikurangi lagi {diskon_member}% dari jumlah tersebut"], HIJAU)

    # --- halaman 2 : diskon berat + seprai/selimut ---
    potongan = []
    for kg in range(5, 11):                             # [M3] range
        potongan.append(f"{kg} kg: {hitung_diskon(kg)}%")
    potongan.append(f"11+ kg: {hitung_diskon(11)}%")
    diskon = ("DISKON BERAT",
              ["Mulai 6 kg diskon 5%, tiap naik 1 kg naik 5% (maks. 30%).",
               "Hanya untuk biaya cuci, tidak berlaku untuk seprai/selimut.",
               "",
               "   ".join(potongan[:4]),
               "   ".join(potongan[4:])], KUNING)

    sprei = ("SEPRAI & SELIMUT",
             [f"Biaya tambahan {format_rp(harga_sprei)} tiap 1 seprai atau 1 selimut.",
              "Dihitung otomatis saat barang dimasukkan ke daftar.",
              "Kalau tidak jadi, hapus barangnya sebelum menekan Selesai.",
              "Sarung bantal & sarung guling tidak dikenakan biaya."], UNGU)

    # --- halaman 3 : membership + pembayaran ---
    keanggotaan = ("MEMBERSHIP",
                   [f"Daftar lewat menu Customer, biaya {format_rp(harga_member)}.",
                    f"Berlaku {masa_member} hari, lalu otomatis habis (bisa daftar ulang).",
                    f"Diskon {diskon_member}% dari TOTAL AKHIR (seprai/selimut ikut).",
                    "Diskon member dihitung setelah diskon berat.",
                    "Admin dapat menonaktifkan keanggotaan kapan saja."], BIRU)

    pembayaran = ("PEMBAYARAN",
                  ["Total dibulatkan ke bawah jadi kelipatan Rp100.",
                   "Tunai: kelipatan Rp100, tidak boleh kurang dari total.",
                   "   Kembalian ditampilkan beserta rincian pecahannya.",
                   "QRIS: nominal harus PAS, tidak ada kembalian.",
                   "Boleh ditulis 100000 atau 100.000.",
                   "Ketik Batal untuk membatalkan sebelum bayar."], KUNING)

    # --- halaman 4 : barang terlarang + aturan hari ---
    terlarang = []
    sekarang = ""
    for barang in sorted(barang_terlarang):             # [M7] set diurutkan jadi list
        potong = "✗ " + barang
        if sekarang == "":
            sekarang = potong
        elif len(sekarang) + 3 + len(potong) <= 58:
            sekarang += "   " + potong
        else:
            terlarang.append(sekarang)
            sekarang = potong
    if sekarang != "":
        terlarang.append(sekarang)
    if len(terlarang) == 0:
        terlarang = ["(belum ada)"]
    kartu_terlarang = ("BARANG TERLARANG (tidak kami terima)", terlarang, MERAH)

    aturan = ("TANGGAL, HARI LIBUR, PENGAMBILAN",
              ["Hari Minggu LIBUR: pesan, ambil, daftar member tidak bisa.",
               "Kalau cucian selesai hari Minggu, pengambilan ke hari Senin.",
               "Ambil cucian dengan menyebut kode pesanan di struk.",
               "Pesanan yang sudah dibuat TIDAK BISA DIBATALKAN."], CYAN)

    return [[layanan_kartu, urutan],
            [diskon, sprei],
            [keanggotaan, pembayaran],
            [kartu_terlarang, aturan]]


def info_toko():
    halaman = susun_halaman_info()
    total = len(halaman)
    nomor = 0
    while nomor < total:                                # [M3] satu layar per halaman, bisa maju & mundur
        layar_baru()
        garis_penuh(CYAN)
        ketik("✦  INFO & PERATURAN TOKO KAMI  ✦", CYAN + BOLD, 0.02, True)
        garis_penuh(CYAN)
        print()
        tinggi = 4
        for judul_kartu, isi_kartu, warna_kartu in halaman[nomor]:      # [M6] unpacking tuple
            kartu(judul_kartu, isi_kartu, warna_kartu)
            tinggi += len(isi_kartu) + 2
        print()
        titik = " ".join("●" if i == nomor else "○" for i in range(total))
        cetak_tengah(f"Halaman {nomor + 1}/{total}    {titik}", KUNING)
        print()
        tinggi += 4

        terakhir = nomor == total - 1
        ucapan = ""
        if terakhir:
            ucapan = "Have a good day! ♥"              # kucing menyapa di halaman terakhir

        # kucing hanya muncul kalau layar cukup lebar dan cukup tinggi
        kucing = None
        ukuran = shutil.get_terminal_size((80, 24))
        if ukuran.columns >= LEBAR_KARTU + 2 + 40 and ukuran.lines > tinggi + 1:
            baris0 = 5
            kol = ukuran.columns - 14
            kandidat = []
            for r in range(baris0 - 1, baris0 + 6):             # [M4] nested loop: baris x kolom
                for c in range(kol - 8, kol + 13):
                    di_kucing = baris0 <= r <= baris0 + 2 and kol - 1 <= c <= kol + 11
                    di_gelembung = ucapan != "" and r >= baris0 + 3     # area gelembung jangan ditimpa bintang
                    if di_kucing == False and di_gelembung == False:
                        kandidat.append((r, c))
            kucing = (baris0, kol, random.sample(kandidat, 12), ucapan)

        # teks petunjuk tombol berubah sesuai halaman
        if terakhir:
            petunjuk = "← Sebelumnya    Enter Kembali ke menu"
        elif nomor == 0:
            petunjuk = "Enter / → Lanjut"
        else:
            petunjuk = "← Sebelumnya    Enter / → Lanjut"

        arah = tunggu_animasi(petunjuk, kucing, nomor > 0, terakhir == False)
        if arah == "mundur":
            nomor -= 1                                  # panah kiri: halaman sebelumnya
        else:
            nomor += 1                                  # Enter / panah kanan: halaman berikutnya
    layar_baru()


# ===== TAMPILAN MENU DENGAN KUCING YANG BERBICARA =====

def rupa_kucing(n, mata, mata_kedip, warna):
    # tiga baris badan kucing pada frame ke-n (tiap 12 frame kucing kedip)
    m = mata
    if n % 12 in (8, 9):
        m = mata_kedip
    return (warna + BOLD + "/\\_/\\".center(9) + RESET,
            warna + BOLD + f"=( {m} )=" + RESET,
            warna + BOLD + "> ^ <".center(9) + RESET)


JARAK_ATAS_MENU = 4          # banyak baris kosong di atas kucing (ubah angka ini kalau mau lebih naik / turun)


def tampil_menu_kucing(judul, warna_judul, baris_tombol, ucapan, warna_kucing, mata, mata_kedip):
    # mencetak: kucing + gelembung ucapan, papan judul, lalu tombol-tombol.
    # hasil = fungsi animasi (dipasang ke tanya) atau None kalau layar terlalu kecil.
    # posisi kucing dihitung RELATIF dari baris input, jadi tetap benar walau layar sudah bergulir.
    lebar_blok = 10 + len(ucapan) + 4           # kucing (9) + sambungan (1) + gelembung
    ruang = spasi_tengah(lebar_blok)
    kiri = len(ruang)
    badan = rupa_kucing(0, mata, mata_kedip, warna_kucing)
    garis = "─" * (len(ucapan) + 2)

    jarak(JARAK_ATAS_MENU)                      # turunkan tampilan dari tepi atas layar supaya kucing tidak terpotong
    print()                                     # baris kosong (tempat bintang)
    print(ruang + badan[0] + " " + KUNING + "╭" + garis + "╮" + RESET)
    print(ruang + badan[1] + KUNING + "─┤ " + RESET + HIJAU + BOLD + ucapan + RESET + KUNING + " │" + RESET)
    print(ruang + badan[2] + " " + KUNING + "╰" + garis + "╯" + RESET)
    print()                                     # baris kosong (tempat bintang)
    papan_judul(judul, warna_judul)
    cetak()
    tinggi_tombol = 0
    for baris in baris_tombol:
        tinggi_tombol += cetak_tombol(baris)

    # jumlah baris dari baris pertama kucing sampai baris input (termasuk 1 baris kosong dari tanya)
    naik = 4 + 3 + 1 + tinggi_tombol + 1

    ukuran = shutil.get_terminal_size((80, 24))
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        return None
    if ukuran.columns < lebar_blok + 22 or ukuran.lines < naik + 3:
        return None                             # layar terlalu kecil: kucing diam saja

    # posisi bintang: di kiri / kanan kucing dan di dua baris kosong atas-bawah
    kandidat = []
    for r in range(-1, 4):                      # [M4] nested loop: baris x kolom
        for c in range(kiri - 7, kiri + lebar_blok + 9):
            di_blok = 0 <= r <= 2 and kiri + 1 <= c <= kiri + lebar_blok
            if di_blok == False and c >= 1:
                kandidat.append((r, c))
    bintang = random.sample(kandidat, 14)

    def animasi(n):
        keluar = "\0337"                        # simpan posisi kursor (di kotak input)
        rupa = rupa_kucing(n, mata, mata_kedip, warna_kucing)
        for i in range(3):                      # [M3]
            keluar += "\0338" + f"\033[{naik - i}A" + f"\033[{kiri + 1}G" + rupa[i]
        hati = " "
        if n % 12 == 9:                         # saat kedip, muncul hati kecil
            hati = MERAH + "♥" + RESET
        keluar += "\0338" + f"\033[{naik}A" + f"\033[{kiri + 9}G" + hati
        for r, c in bintang:                    # bintang berkelap-kelip acak
            keluar += "\0338" + f"\033[{naik - r}A" + f"\033[{c}G" + random.choice(BINTANG) + RESET
        keluar += "\0338"                       # kembalikan kursor ke kotak input
        sys.stdout.write(keluar)
        sys.stdout.flush()

    return animasi


# ===== MENU CUSTOMER =====

# ===== CUSTOMER 4 : RATING & REVIEW + BINTANG DI DASHBOARD =====

# [M6] tuple: gambar 1 bintang pixel (9 kolom x 8 baris pixel). '#' = pixel menyala.
# 2 baris pixel digabung jadi 1 baris teks pakai karakter setengah blok (▀ ▄ █)
BENTUK_BINTANG = ("....#....",
                  "...###...",
                  "#########",
                  ".#######.",
                  "..#####..",
                  "..#####..",
                  ".###.###.",
                  ".##...##.")
WARNA_BINTANG_ISI = "\033[38;5;220;1m"        # kuning emas
WARNA_BINTANG_KOSONG = "\033[38;5;242m"       # abu-abu (bintang kosong)


def rata_rata_rating():
    # rata-rata bintang dari semua review, dibulatkan ke kelipatan 0.5 (supaya bisa bintang setengah)
    if len(ulasan) == 0:
        return 0.0
    total = 0
    for u in ulasan:                            # [M3]
        total += u["bintang"]
    return round(total / len(ulasan) * 2) / 2


def teks_bintang(nilai):
    # bintang kecil 1 baris untuk kartu review, misal 4 -> ★★★★☆
    return KUNING + "★" * nilai + ABU + "☆" * (5 - nilai) + RESET


def tampil_bintang():
    # 5 bintang besar di bawah papan nama + tulisan "X Review". hasil = jumlah baris yang dicetak
    nilai = rata_rata_rating()
    jumlah = len(ulasan)
    kiri = spasi_tengah(5 * 9 + 4 * 2)
    print()
    for baris in range(4):                      # [M4] nested loop: baris teks x bintang x kolom
        potongan = []
        for i in range(5):
            isi = min(1.0, max(0.0, nilai - i))     # 1 = penuh, 0.5 = setengah, 0 = kosong
            teks = ""
            for kolom in range(9):
                atas = BENTUK_BINTANG[baris * 2][kolom] == "#"
                bawah = BENTUK_BINTANG[baris * 2 + 1][kolom] == "#"
                if atas and bawah:
                    huruf = "█"
                elif atas:
                    huruf = "▀"
                elif bawah:
                    huruf = "▄"
                else:
                    teks += " "
                    continue
                if isi >= 1 or (isi == 0.5 and kolom <= 4):
                    teks += WARNA_BINTANG_ISI + huruf + RESET
                else:
                    teks += WARNA_BINTANG_KOSONG + huruf + RESET
            potongan.append(teks)
        print(kiri + "  ".join(potongan))
    if jumlah == 0:
        cetak_tengah(f"{ABU}Belum ada review - jadi yang pertama! (Customer > 4){RESET}")
    else:
        cetak_tengah(f"{KUNING}{BOLD}{nilai:.1f} / 5{RESET}   {ABU}|{RESET}   "
                     f"{CYAN}\033[4m{jumlah} Review{RESET}   {ABU}(tekan E untuk lihat){RESET}")
    return 6


def beri_rating():
    layar_baru()
    judul("BERI RATING & REVIEW", UNGU)
    cetak_tengah("Ceritakan pengalamanmu di Laundry Arva & Ali!")
    nama = ""
    while nama == "":
        nama = tanya("Nama kamu: ").strip()
        if nama == "":
            cetak_tengah(f"{MERAH}Nama tidak boleh kosong!{RESET}")
    nama = nama[:20]
    bintang = input_angka("Bintang (1-5): ", True, 1, 5)
    komen = tanya("Komentar: ").strip()[:200]
    if komen == "":
        komen = "(tanpa komentar)"
    ulasan.append({"nama": nama, "bintang": bintang, "komen": komen, "tgl": tanggal_ini})
    cetak_tengah(teks_bintang(bintang))
    cetak_tengah(f"{HIJAU}Terima kasih {nama}, review kamu sudah tersimpan!{RESET}")
    tanya("\nTekan Enter untuk kembali...")


def tampil_review():
    # tampilan seperti Play Store: ringkasan rating di atas, lalu kartu review (terbaru dulu)
    layar_baru()
    judul("REVIEW PELANGGAN", KUNING)
    if len(ulasan) == 0:
        cetak_tengah("Belum ada review.")
        tanya("\nTekan Enter untuk kembali...")
        return

    # --- ringkasan: rata-rata + grafik batang jumlah tiap bintang ---
    nilai = rata_rata_rating()
    jumlah = len(ulasan)
    total = 0
    for u in ulasan:
        total += u["bintang"]
    cetak_tengah(f"{KUNING}{BOLD}{total / jumlah:.1f}{RESET}  dari 5   ({jumlah} review)")
    print()
    kiri = spasi_tengah(40)
    for n in range(5, 0, -1):                   # [M3] 5 sampai 1
        banyak = 0
        for u in ulasan:
            if u["bintang"] == n:
                banyak += 1
        panjang = round(banyak / jumlah * 24)
        print(kiri + f"{n} {KUNING}★{RESET} " + KUNING + "█" * panjang + ABU + "░" * (24 - panjang)
              + RESET + f" {banyak}")
    print()

    # --- kartu review, 3 per halaman ---
    urut = ulasan[::-1]                         # [M6] slicing: balik urutan, terbaru di atas
    per_halaman = 3
    for mulai in range(0, len(urut), per_halaman):
        for u in urut[mulai:mulai + per_halaman]:
            lebar = 56
            kiri = spasi_tengah(lebar + 2)
            print(kiri + ABU + "╭" + "─" * lebar + "╮" + RESET)
            kepala = f"{BOLD}{u['nama']}{RESET}"
            tgl = format_tanggal(u["tgl"])
            sisa = lebar - 2 - len(u["nama"]) - len(tgl)
            print(kiri + ABU + "│" + RESET + " " + kepala + " " * sisa + ABU + tgl + " " + "│" + RESET)
            print(kiri + ABU + "│" + RESET + " " + teks_bintang(u["bintang"]) + " " * (lebar - 6)
                  + ABU + "│" + RESET)
            for baris in textwrap.wrap(u["komen"], lebar - 2):
                print(kiri + ABU + "│" + RESET + " " + baris.ljust(lebar - 2) + " " + ABU + "│" + RESET)
            print(kiri + ABU + "╰" + "─" * lebar + "╯" + RESET)
        if mulai + per_halaman < len(urut):
            if tanya("\nEnter = lihat lagi, 0 = selesai: ").strip() == "0":
                return
        else:
            tanya("\nSelesai. Tekan Enter untuk kembali...")


def menu_customer():
    layar_baru()
    while True:
        animasi = tampil_menu_kucing(
            "MENU CUSTOMER", HIJAU,
            [[("0", "Info & Peraturan", CYAN), ("1", "Pesanan Baru", HIJAU),
              ("2", "Ambil Cucian", KUNING), ("3", "Daftar Member", UNGU),
              ("4", "Beri Rating", ORANYE)],
             [("5", "Kembali", MERAH)]],
            "Pembeli adalah raja!", ORANYE, "o.o", "-.o")
        pilihan = tanya("\nPilih: ", animasi).strip()

        if pilihan == "0":
            info_toko()
        elif pilihan == "1":
            pesanan_baru()
        elif pilihan == "2":
            ambil_cucian()
        elif pilihan == "3":
            daftar_member()
        elif pilihan == "4":
            beri_rating()
            layar_baru()
        elif pilihan == "5":
            break
        else:
            cetak_tengah(f"{MERAH}Menu tidak valid!{RESET}")


# ===== ADMIN 1 : RIWAYAT PESANAN (hanya lihat dan cari, tidak ada pembatalan) =====

def tampil_riwayat():
    if len(riwayat) == 0:
        cetak_tengah("Belum ada riwayat pesanan.")
        return
    # [M4] nested loop: luar = tiap pesanan, dalam = tiap barang
    for kode in riwayat:
        data = riwayat[kode]
        cetak(f"\n[{kode}] {data['nama']} | {data['layanan']} | {data['berat']} kg | {format_rp(data['total'])} | {data['metode']}")
        cetak(f"   Masuk: {format_tanggal(data['tgl_masuk'])} | Status: {warna_status(data['status'])}")
        if data["status"] == "Diambil":
            cetak(f"   Diambil: {format_tanggal(data['tgl_ambil'])}")
        cetak("   Barang:")
        for barang in data["barang"]:
            cetak(f"      - {barang}")


def cari_riwayat():
    cari = tanya("Cari nama pelanggan: ").strip().lower()
    ketemu = False
    for kode, data in riwayat.items():          # [M7] items() -> key dan value sekaligus
        if cari in data["nama"].lower():
            cetak(f"[{kode}] {data['nama']} | {data['layanan']} | {format_rp(data['total'])} | {warna_status(data['status'])}")
            ketemu = True
    if ketemu == False:
        cetak_tengah(f"{MERAH}Pesanan tidak ditemukan.{RESET}")


def menu_riwayat():
    layar_baru()
    while True:
        judul("RIWAYAT PESANAN")
        cetak("1. Lihat semua riwayat")
        cetak("2. Cari berdasarkan nama")
        cetak("3. Kembali")
        pilihan = tanya("Pilih: ").strip()
        if pilihan == "1":
            tampil_riwayat()
        elif pilihan == "2":
            cari_riwayat()
        elif pilihan == "3":
            break
        else:
            cetak_tengah(f"{MERAH}Menu tidak valid!{RESET}")


# ===== ADMIN 2 : BARANG TERLARANG [M7] set: add, discard =====

def menu_terlarang():
    layar_baru()
    while True:
        judul("BARANG TERLARANG")
        cetak("1. Lihat daftar")
        cetak("2. Tambah barang terlarang")
        cetak("3. Hapus dari daftar terlarang")
        cetak("4. Kembali")
        pilihan = tanya("Pilih: ").strip()

        if pilihan == "1":
            if len(barang_terlarang) == 0:
                cetak_tengah("(daftar kosong)")
            for barang in sorted(barang_terlarang):
                cetak(f"- {barang}")

        elif pilihan == "2":
            barang = tanya("Nama barang: ").lower().strip()
            if barang == "":
                cetak_tengah(f"{MERAH}Nama barang tidak boleh kosong!{RESET}")
            elif barang in barang_terlarang:
                cetak_tengah("Barang sudah ada di daftar.")
            else:
                barang_terlarang.add(barang)            # [M7] tambah ke set
                cetak_tengah(f"{HIJAU}Ditambahkan. Info toko ikut diperbarui otomatis.{RESET}")

        elif pilihan == "3":
            barang = tanya("Nama barang: ").lower().strip()
            if barang in barang_terlarang:
                if konfirmasi(f"Yakin ingin menghapus '{barang}' dari daftar terlarang?"):
                    barang_terlarang.discard(barang)    # [M7] discard tidak error kalau tidak ada
                    cetak_tengah(f"{HIJAU}Dihapus. Info toko ikut diperbarui otomatis.{RESET}")
                else:
                    cetak_tengah("Penghapusan dibatalkan.")
            else:
                cetak_tengah(f"{MERAH}Barang tidak ada di daftar!{RESET}")

        elif pilihan == "4":
            break

        else:
            cetak_tengah(f"{MERAH}Menu tidak valid!{RESET}")


# ===== ADMIN 3 : MEMBER (cek status, tampilkan semua, nonaktifkan) =====

def cek_status_member():
    nama = tanya("Nama member: ").strip().title()
    if nama not in member:
        cetak_tengah(f"{MERAH}Belum pernah terdaftar sebagai member.{RESET}")
        return
    daftar = member[nama]["daftar"]
    berakhir = tambah_hari(daftar, masa_member - 1)
    cetak(f"{nama}: {status_member(nama)}")
    cetak(f"   Daftar   : {format_tanggal(daftar)}")
    cetak(f"   Berakhir : {format_tanggal(berakhir)}")


def baris_luar(isi, panjang, lebar_dalam):
    # satu baris di dalam kotak besar: isi (panjang huruf asli = 'panjang') ditaruh di tengah
    sisa = lebar_dalam - panjang
    kiri_s = sisa // 2
    return BIRU + "║" + RESET + " " * kiri_s + isi + " " * (sisa - kiri_s) + BIRU + "║" + RESET


def tampil_semua_member():
    if len(member) == 0:
        cetak_tengah("Belum ada member.")
        return

    # siapkan data tiap member: (nama, tanggal daftar, teks status, warna status)
    data_baris = []
    for nama, data in member.items():           # [M7] items() -> key dan value sekaligus
        teks, warna = status_member_data(nama)
        data_baris.append((nama, format_tanggal(data["daftar"]), teks, warna))

    # lebar tiap kolom = teks terpanjang di kolom itu
    w1 = len("NAMA")
    w2 = len("TANGGAL DAFTAR")
    w3 = len("STATUS")
    for nama, tgl, teks, warna in data_baris:   # [M6] unpacking tuple
        w1 = max(w1, len(nama))
        w2 = max(w2, len(tgl))
        w3 = max(w3, len(teks))

    lebar_kotak = (w1 + 2) + (w2 + 2) + (w3 + 2) + 4    # persegi panjang member (termasuk garis tepi)
    dalam = lebar_kotak + 2                              # isi kotak besar (sisakan 1 spasi kiri-kanan)
    kiri = spasi_tengah(dalam + 2)                       # supaya seluruh tabel di tengah layar

    judul_tabel = "DAFTAR SEMUA MEMBER"
    kolom = (" " + "NAMA".center(w1 + 2) + " " + "TANGGAL DAFTAR".center(w2 + 2)
             + " " + "STATUS".center(w3 + 2) + " ")

    print()
    print(kiri + BIRU + "╔" + "═" * dalam + "╗" + RESET)
    print(kiri + baris_luar(BOLD + judul_tabel + RESET, len(judul_tabel), dalam))
    print(kiri + baris_luar("", 0, dalam))
    print(kiri + baris_luar(KUNING + BOLD + kolom + RESET, lebar_kotak, dalam))

    for nama, tgl, teks, warna in data_baris:   # satu persegi panjang untuk tiap member
        atas = CYAN + "┌" + "─" * (w1 + 2) + "┬" + "─" * (w2 + 2) + "┬" + "─" * (w3 + 2) + "┐" + RESET
        tengah = (CYAN + "│" + RESET + " " + nama.ljust(w1) + " "
                  + CYAN + "│" + RESET + " " + tgl.ljust(w2) + " "
                  + CYAN + "│" + RESET + " " + warna + teks.ljust(w3) + RESET + " "
                  + CYAN + "│" + RESET)
        bawah = CYAN + "└" + "─" * (w1 + 2) + "┴" + "─" * (w2 + 2) + "┴" + "─" * (w3 + 2) + "┘" + RESET
        print(kiri + baris_luar(atas, lebar_kotak, dalam))
        print(kiri + baris_luar(tengah, lebar_kotak, dalam))
        print(kiri + baris_luar(bawah, lebar_kotak, dalam))

    total = f"Total: {len(data_baris)} member"
    print(kiri + baris_luar("", 0, dalam))
    print(kiri + baris_luar(total, len(total), dalam))
    print(kiri + BIRU + "╚" + "═" * dalam + "╝" + RESET)


def nonaktifkan_member():
    nama = tanya("Nama member yang dinonaktifkan: ").strip().title()
    if nama not in member:
        cetak_tengah(f"{MERAH}Member tidak ditemukan!{RESET}")
    elif member[nama]["aktif"] == False:
        cetak_tengah("Member ini sudah dinonaktifkan.")
    elif sisa_hari_member(nama) == 0:
        cetak_tengah("Keanggotaan ini sudah habis, tidak perlu dinonaktifkan.")
    elif konfirmasi(f"Yakin ingin menonaktifkan member {nama}?"):
        member[nama]["aktif"] = False                   # [M7] ubah nilai di dalam dictionary
        cetak_tengah(f"{HIJAU}Member {nama} berhasil dinonaktifkan.{RESET}")
    else:
        cetak_tengah("Penonaktifan dibatalkan.")


# ===== LOGIN & MENU ADMIN =====

def login_admin():
    kesempatan = 3
    while kesempatan > 0:                       # [M3]
        pw = tanya("Password admin: ")
        if pw == password_admin:
            loading("Memverifikasi password", 1.0)
            return True
        kesempatan -= 1
        cetak_tengah(f"{MERAH}Password salah! Sisa kesempatan: {kesempatan}{RESET}")
    cetak_tengah(f"{MERAH}Akses admin ditolak.{RESET}")
    return False


def menu_admin():
    layar_baru()
    while True:
        animasi = tampil_menu_kucing(
            "MENU ADMIN", BIRU,
            [[("1", "Riwayat Pesanan", BIRU), ("2", "Status Member", CYAN),
              ("3", "Semua Member", HIJAU), ("4", "Nonaktifkan", ORANYE),
              ("5", "Barang Terlarang", UNGU)],
             [("6", "Kembali", MERAH)]],
            "Admin telah datang!", CYAN, "■.■", "-.■")
        pilihan = tanya("\nPilih: ", animasi).strip()

        if pilihan == "6":
            break
        elif pilihan == "1":
            menu_riwayat()                      # punya menu sendiri, kembalinya langsung bersihkan layar
        elif pilihan == "5":
            menu_terlarang()
        elif pilihan == "2":
            cek_status_member()
            tanya("\nTekan Enter untuk kembali ke menu admin...")
        elif pilihan == "3":
            tampil_semua_member()
            tanya("\nTekan Enter untuk kembali ke menu admin...")
        elif pilihan == "4":
            nonaktifkan_member()
            tanya("\nTekan Enter untuk kembali ke menu admin...")
        else:
            cetak_tengah(f"{MERAH}Menu tidak valid!{RESET}")
            time.sleep(1)
        layar_baru()                            # tiap selesai satu aksi: menu admin digambar lagi dari paling atas


# ===== MAJUKAN HARI (simulasi) =====

def maju_hari():
    global tanggal_ini                          # [M5] wajib 'global' karena nilainya diubah
    tambah = input_angka("Majukan berapa hari? ", True, 1, 30)
    loading(f"Melompat {tambah} hari ke depan", 1.5)
    tanggal_ini = tambah_hari(tanggal_ini, tambah)
    ketik(f"Sekarang: {format_tanggal(tanggal_ini)}.", HIJAU, 0.02, True)


# ===== PAPAN NAMA BESAR + KUCING BERKACAMATA (bagian atas dashboard) =====

# [M7] dictionary: huruf besar dibentuk dari 5 baris karakter blok (tiap huruf lebar 5 kolom)
HURUF_BESAR = {
    "L": ["█    ", "█    ", "█    ", "█    ", "█████"],
    "A": [" ███ ", "█   █", "█████", "█   █", "█   █"],
    "U": ["█   █", "█   █", "█   █", "█   █", " ███ "],
    "N": ["█   █", "██  █", "█ █ █", "█  ██", "█   █"],
    "D": ["████ ", "█   █", "█   █", "█   █", "████ "],
    "R": ["████ ", "█   █", "████ ", "█  █ ", "█   █"],
    "Y": ["█   █", " █ █ ", "  █  ", "  █  ", "  █  "],
    "V": ["█   █", "█   █", "█   █", " █ █ ", "  █  "],
    "I": ["█████", "  █  ", "  █  ", "  █  ", "█████"],
    "&": [" ██  ", "█  █ ", " ██  ", "█  ██", " ██ █"],
    " ": ["   ", "   ", "   ", "   ", "   "],
}


def huruf_besar(teks):
    # ubah teks menjadi 5 baris huruf besar (antar huruf diberi 1 kolom jarak)
    hasil = []
    for baris in range(5):                      # [M4] nested loop: baris x huruf
        potongan = ""
        for h in teks:
            potongan += HURUF_BESAR[h][baris] + " "
        hasil.append(potongan[:-1])
    return hasil


def papan_nama():
    # papan nama besar "LAUNDRY ARVA & ALI" dengan kucing berkacamata duduk di atasnya.
    # kalau terminal terlalu sempit, diganti papan judul biasa.
    baris1 = huruf_besar("LAUNDRY")
    baris2 = huruf_besar("ARVA & ALI")
    isi_lebar = max(len(baris1[0]), len(baris2[0]))
    baris1 = [b.ljust(len(baris1[0])) for b in baris1]      # samakan panjang tiap baris supaya huruf lurus
    baris2 = [b.ljust(len(baris2[0])) for b in baris2]
    lebar = isi_lebar + 10                      # lebar papan termasuk bingkai
    if lebar_layar() < lebar + 2:
        papan_judul("LAUNDRY ARVA & ALI", ORANYE)
        return None

    kiri = spasi_tengah(lebar)
    tepi = "\033[48;5;214m"                     # bingkai oranye
    dalam = "\033[48;5;23m"                     # isi papan biru tua
    emas = "\033[38;5;220;1m"
    biru_muda = "\033[38;5;159;1m"
    PUTIH = "\033[97;1m"

    # kucing berkacamata, tepat di tengah atas papan
    kucing = [
        ORANYE + BOLD + "/\\_/\\".center(8) + RESET,
        ORANYE + BOLD + "=(" + PUTIH + "⌐■_■" + ORANYE + BOLD + ")=" + RESET,
        ORANYE + BOLD + "> ^ <".center(8) + RESET,
    ]
    ruang_kucing = spasi_tengah(8)
    print()
    for baris in kucing:                        # [M3]
        print(ruang_kucing + baris)

    def baris_papan(isi, warna_huruf):
        sisa = lebar - 2 - len(isi)
        kiri_s = sisa // 2
        print(kiri + tepi + " " + dalam + " " * kiri_s + warna_huruf + isi
              + " " * (sisa - kiri_s) + RESET + tepi + " " + RESET)

    print(kiri + "\033[38;5;214m" + "▄" * lebar + RESET)
    baris_papan("", emas)
    for b in baris1:
        baris_papan(b, emas)
    baris_papan("", emas)
    for b in baris2:
        baris_papan(b, biru_muda)
    baris_papan("", emas)
    print(kiri + "\033[48;5;238m\033[38;5;214m" + "▀" * lebar + RESET)
    # hasil = (kolom kiri kucing, jumlah baris dari baris pertama kucing sampai bawah papan)
    return (len(ruang_kucing), 3 + 1 + 5 + 1 + 5 + 1 + 1 + 1)


def buat_animasi_papan(kiri, naik):
    # kucing berkacamata di papan nama bergerak: kacamata berkilau, kedip + hati, telinga berkedut.
    # 'naik' = jumlah baris dari baris pertama kucing sampai baris input (posisi relatif).
    # hasil = fungsi animasi (dipasang ke tanya) atau None kalau layar terlalu kecil.
    ukuran = shutil.get_terminal_size((80, 24))
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        return None
    if ukuran.lines < naik + 6:
        return None                             # layar kurang tinggi: kucing diam saja

    PUTIH = "\033[97;1m"
    # posisi bintang: di kiri / kanan kucing dan di baris-baris kosong atasnya
    kandidat = []
    for r in range(-3, 3):                      # [M4] nested loop: baris x kolom
        for c in range(max(1, kiri - 14), kiri + 23):
            dekat_kucing = r >= -1 and kiri <= c <= kiri + 10
            if dekat_kucing == False:
                kandidat.append((r, c))
    bintang = random.sample(kandidat, 12)

    def animasi(n):
        fase = n % 16                           # satu putaran gerakan = 16 frame
        telinga = "/\\_/\\"
        kaca = "⌐■_■"
        mulut = "> ^ <"
        hati = " "
        if fase == 6:                           # kilau di lensa kiri
            kaca = "⌐" + KUNING + "✦" + PUTIH + "_■"
        elif fase == 7:                         # kilau pindah ke lensa kanan
            kaca = "⌐■_" + KUNING + "✦" + PUTIH
        elif fase in (10, 11):                  # kedip + hati kecil
            kaca = "⌐-_-"
            mulut = "> w <"
            hati = MERAH + "♥" + RESET
        elif fase in (13, 14):                  # telinga kiri berkedut
            telinga = "/|_/\\"
        rupa = (ORANYE + BOLD + telinga.center(8) + RESET,
                ORANYE + BOLD + "=(" + PUTIH + kaca + ORANYE + BOLD + ")=" + RESET,
                ORANYE + BOLD + mulut.center(8) + RESET)

        keluar = "\0337"                        # simpan posisi kursor (di kotak input)
        for i in range(3):                      # [M3]
            keluar += "\0338" + f"\033[{naik - i}A" + f"\033[{kiri + 1}G" + rupa[i]
        keluar += "\0338" + f"\033[{naik + 1}A" + f"\033[{kiri + 10}G" + hati
        for r, c in bintang:                    # bintang berkelap-kelip acak
            keluar += "\0338" + f"\033[{naik - r}A" + f"\033[{c}G" + random.choice(BINTANG) + RESET
        keluar += "\0338"                       # kembalikan kursor ke kotak input
        sys.stdout.write(keluar)
        sys.stdout.flush()

    return animasi


# ===== PROGRAM UTAMA =====

garis_penuh(CYAN)
ketik("SISTEM MANAJEMEN LAUNDRY", CYAN + BOLD, 0.04, True)
garis_penuh(CYAN)
ketik("Baru pertama kali? Pilih A (Customer), lalu ketik 0", "", 0.02, True)
ketik("untuk melihat info dan peraturan toko kami.", "", 0.02, True)

while True:
    libur = is_minggu(tanggal_ini)              # hari Minggu = toko libur
    jarak()
    posisi_kucing = papan_nama()                # (kolom kucing, tinggi blok) atau None kalau layar sempit
    baris_bintang = tampil_bintang()            # 5 bintang + "X Review" di bawah papan nama
    print()
    papan_judul("DASHBOARD LAUNDRY", ORANYE)
    print()
    ketik(f"Hari ini: {format_tanggal(tanggal_ini)}", KUNING, 0.015, True)
    if libur:
        cetak_tengah("** HARI MINGGU: TOKO LIBUR, menu Customer tidak bisa diakses **", MERAH)
        tombol_customer = ("A", "Customer (libur)", ABU)
    else:
        tombol_customer = ("A", "Customer", HIJAU)

    cetak()
    tinggi_tombol = cetak_tombol([tombol_customer, ("B", "Admin", BIRU), ("C", "Majukan Hari", KUNING),
                                  ("E", "Review", CYAN)])
    tinggi_tombol += cetak_tombol([("D", "Keluar", MERAH)])      # Keluar sendirian di tengah

    animasi = None
    if posisi_kucing != None:
        # baris setelah papan nama: kosong(1) + judul(3) + kosong(1) + tanggal(1) + [libur(1)]
        #                           + kosong(1) + tombol + kosong dari tanya(1)
        setelah = baris_bintang + 1 + 3 + 1 + 1 + 1 + tinggi_tombol + 1
        if libur:
            setelah += 1
        animasi = buat_animasi_papan(posisi_kucing[0], posisi_kucing[1] + setelah)
    pilihan = tanya("\nPilih menu: ", animasi).strip().upper()

    if pilihan == "A":
        if libur:
            cetak_tengah(f"{MERAH}Hari Minggu toko libur, menu Customer tidak bisa diakses!{RESET}")
        else:
            menu_customer()
            layar_baru()
    elif pilihan == "B":
        if login_admin():
            menu_admin()
            layar_baru()
    elif pilihan == "C":
        maju_hari()
        time.sleep(1.2)                         # beri waktu membaca tanggal baru, lalu layar dibersihkan
        layar_baru()
    elif pilihan == "E":
        tampil_review()
        layar_baru()
    elif pilihan == "D":
        ketik("Terima kasih telah menggunakan layanan kami!", HIJAU, 0.03, True)
        break
    else:
        cetak_tengah(f"{MERAH}Menu tidak valid!{RESET}")
