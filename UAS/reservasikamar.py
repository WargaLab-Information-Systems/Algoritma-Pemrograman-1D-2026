from colorama import Fore, Style, init
from datetime import datetime, timedelta

init(autoreset=True)

# ================= DATA HOTEL =================

kamar = (
    ("Standard Room", 250000, "Kamar nyaman dengan fasilitas dasar"),
    ("Superior Room", 350000, "Kamar lebih luas dan nyaman"),
    ("Deluxe Room", 500000, "Kamar luas dengan fasilitas lebih lengkap"),
    ("Suite Room", 850000, "Kamar premium dengan ruang tidur dan ruang santai")
)

reservasi = []

kapasitas_kamar = [5, 4, 3, 2]
stok = kapasitas_kamar.copy()

nomor = 1

# ================= WARNA =================

biru = Fore.CYAN
hijau = Fore.GREEN
merah = Fore.RED
kuning = Fore.YELLOW
putih = Fore.WHITE
ungu = Fore.MAGENTA
abu = Fore.LIGHTBLACK_EX
tebal = Style.BRIGHT
reset = Style.RESET_ALL


# ================= DESAIN TAMPILAN =================

def garis():
    print(biru + "╔" + "═" * 62 + "╗")


def garis_bawah():
    print(biru + "╚" + "═" * 62 + "╝")


def pemisah():
    print(abu + "─" * 64)


def judul(teks):
    print()
    garis()
    print(biru + "║" + " " * 62 + "║")
    print(biru + "║" + ungu + tebal + teks.center(62) + biru + "║")
    print(biru + "║" + " " * 62 + "║")
    garis_bawah()
    print()


def pesan_sukses(teks):
    print(hijau + tebal + "\n[✓] " + teks)


def pesan_error(teks):
    print(merah + tebal + "\n[!] " + teks)


def pesan_info(teks):
    print(kuning + "[i] " + teks)


def rupiah(angka):
    return "Rp {:,}".format(angka).replace(",", ".")


def waktu_sekarang():
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


# ================= FUNGSI BANTU =================

def input_angka(teks, minimal=None, maksimal=None):
    while True:
        try:
            angka = int(input(teks))

            if minimal is not None and angka < minimal:
                pesan_error(f"Minimal input adalah {minimal}!")

            elif maksimal is not None and angka > maksimal:
                pesan_error(f"Maksimal input adalah {maksimal}!")

            else:
                return angka

        except ValueError:
            pesan_error("Input harus berupa angka!")


def input_nama(teks):
    while True:
        nama = input(teks).strip()

        if nama == "":
            pesan_error("Nama tidak boleh kosong!")

        elif not all(huruf.isalpha() or huruf.isspace() for huruf in nama):
            pesan_error("Nama hanya boleh berisi huruf!")

        else:
            return nama


def input_teks(teks):
    while True:
        isi = input(teks).strip()

        if isi == "":
            pesan_error("Input tidak boleh kosong!")

        else:
            return isi


def input_konfirmasi(teks):
    while True:
        pilihan = input(teks).lower().strip()

        if pilihan == "iya" or pilihan == "tidak":
            return pilihan

        pesan_error("Masukkan iya atau tidak!")


def input_tanggal(teks):
    while True:
        try:
            tanggal = input(teks).strip()
            tanggal = datetime.strptime(tanggal, "%d-%m-%Y").date()

            if tanggal < datetime.now().date():
                pesan_error("Tanggal tidak boleh sudah lewat!")

            else:
                return tanggal

        except ValueError:
            pesan_error("Format tanggal salah! Gunakan DD-MM-YYYY.")


# Khusus tanggal Check-out untuk kebutuhan pengujian.
# Tanggal boleh diisi secara manual, termasuk tanggal yang sudah lewat.

def input_tanggal_checkout(teks):
    while True:
        try:
            tanggal = input(teks).strip()
            return datetime.strptime(tanggal, "%d-%m-%Y").date()

        except ValueError:
            pesan_error("Format tanggal salah! Gunakan DD-MM-YYYY.")


# ================= DAFTAR KAMAR =================

def tampilkan_kamar():
    judul("DAFTAR TIPE KAMAR HOTEL PARIYAMA")

    for i in range(len(kamar)):
        print()
        print(biru + "┌" + "─" * 62 + "┐")
        print(biru + "│ " + kuning + tebal + f"{i + 1}. {kamar[i][0]}" + biru + " " * (60 - len(f"{i + 1}. {kamar[i][0]}")) + "│")
        print(biru + "├" + "─" * 62 + "┤")
        print(biru + "│ " + putih + "Deskripsi : " + kamar[i][2] + biru + " " * max(0, 49 - len(kamar[i][2])) + "│")
        print(biru + "│ " + putih + "Harga     : " + hijau + tebal + rupiah(kamar[i][1]) + putih + " / malam" + biru + " " * 30 + "│")
        print(biru + "│ " + putih + "Tersedia  : " + hijau + str(stok[i]) + " kamar" + biru + " " * 43 + "│")
        print(biru + "└" + "─" * 62 + "┘")

    print()


# ================= PEMBAYARAN TUNAI =================

def pembayaran_tunai(total):
    judul("PEMBAYARAN TUNAI")

    print(putih + "Total Pembayaran  : " + hijau + tebal + rupiah(total))
    pemisah()

    sisa_tagihan = total
    total_dibayar = 0

    while sisa_tagihan > 0:

        print(kuning + "\nSisa tagihan      : " + tebal + rupiah(sisa_tagihan))

        bayar = input_angka(
            kuning + "Masukkan jumlah uang: Rp " + putih, 1
        )

        total_dibayar += bayar

        if bayar < sisa_tagihan:
            sisa_tagihan -= bayar

            pesan_error("Pembayaran belum lunas!")
            print(putih + "Uang diterima     : " + hijau + rupiah(bayar))
            print(putih + "Sisa tagihan      : " + kuning + rupiah(sisa_tagihan))
            pesan_info("Silakan bayar kekurangannya.")

        else:
            kembalian = bayar - sisa_tagihan
            sisa_tagihan = 0

            pesan_sukses("PEMBAYARAN BERHASIL!")
            pemisah()

            print(putih + "Total Tagihan     : " + rupiah(total))
            print(putih + "Total Uang Diterima: " + hijau + rupiah(total_dibayar))
            print(putih + "Kembalian         : " + kuning + tebal + rupiah(kembalian))

            pecahan = [100000, 50000, 20000, 10000, 5000, 2000, 1000]

            if kembalian > 0:
                print(kuning + "\nRINCIAN KEMBALIAN")
                pemisah()

                sisa = kembalian

                for nilai in pecahan:
                    jumlah = sisa // nilai

                    if jumlah > 0:
                        print(putih + f"{jumlah} x {rupiah(nilai)}")
                        sisa %= nilai

                if sisa > 0:
                    print(putih + "Sisa:", rupiah(sisa))

            return total_dibayar, kembalian


# ================= PEMBAYARAN TRANSFER =================

def pembayaran_transfer(total):
    judul("PEMBAYARAN TRANSFER BCA")

    print(biru + "INFORMASI REKENING")
    pemisah()

    print(putih + "Bank           : " + kuning + "BCA")
    print(putih + "Nomor Rekening : " + kuning + "1234567890")
    print(putih + "Atas Nama      : " + kuning + "HOTEL PARIYAMA")

    pemisah()

    print(putih + "Total Tagihan  : " + hijau + tebal + rupiah(total))
    pesan_info("Nominal transfer harus sesuai dengan tagihan.")

    while True:
        bayar = input_angka(
            kuning + "\nMasukkan nominal transfer: Rp " + putih, 1
        )

        if bayar < total:
            pesan_error("Transfer kurang!")
            print(kuning + "Kekurangan:", rupiah(total - bayar))

        elif bayar > total:
            pesan_error("Transfer tidak boleh melebihi tagihan!")
            print(kuning + "Kelebihan:", rupiah(bayar - total))

        else:
            pesan_sukses("PEMBAYARAN TRANSFER BERHASIL!")
            pemisah()

            print(putih + "Total Tagihan  :", rupiah(total))
            print(putih + "Total Transfer :", hijau + rupiah(bayar))

            return bayar, 0


# ================= BUKTI PEMBAYARAN =================

def bukti_pembayaran(data):
    judul("BUKTI PEMBAYARAN")

    print(hijau + tebal + "HOTEL PARIYAMA".center(64))
    print(kuning + "BUKTI TRANSAKSI RESERVASI".center(64))
    pemisah()

    print(putih + "Kode Reservasi   : " + kuning + data["kode"])
    print(putih + "Nama Pemesan     : " + data["nama"])
    print(putih + "Tipe Kamar       : " + data["kamar"])
    print(putih + "Lama Menginap    : " + str(data["malam"]) + " malam")
    print(putih + "Harga per Malam  : " + rupiah(data["harga"]))

    pemisah()

    print(putih + "Total Tagihan    : " + hijau + tebal + rupiah(data["total"]))
    print(putih + "Metode Bayar     : " + data["metode"])
    print(putih + "Jumlah Dibayar   : " + hijau + rupiah(data["jumlah_dibayar"]))
    print(putih + "Kembalian        : " + kuning + rupiah(data["kembalian"]))

    pemisah()

    print(putih + "Tanggal Pesan    : " + data["tanggal"])
    print(putih + "Tanggal Check-in : " + data["tanggal_checkin"].strftime("%d-%m-%Y"))
    print(putih + "Tanggal Check-out: " + data["tanggal_checkout"].strftime("%d-%m-%Y"))

    pemisah()

    print(hijau + tebal + "PEMBAYARAN SELESAI".center(64))
    print(putih + "Terima kasih telah memesan di HOTEL PARIYAMA".center(64))

    garis_bawah()


# ================= RESERVASI KAMAR =================

def pesan_kamar():
    global nomor

    tampilkan_kamar()

    pilihan = input_angka(
        kuning + "Pilih tipe kamar (1-4): " + putih,
        1,
        4
    )

    index = pilihan - 1

    if stok[index] <= 0:
        pesan_error("Maaf, kamar tersebut sudah habis!")
        return

    nama = input_nama("Masukkan nama pemesan: ")
    malam = input_angka("Lama menginap (malam): ", 1)

    tanggal_checkin = input_tanggal(
        "Masukkan tanggal Check-in (DD-MM-YYYY): "
    )

    tanggal_checkout = tanggal_checkin + timedelta(days=malam)

    nama_kamar = kamar[index][0]
    harga = kamar[index][1]
    total = harga * malam

    judul("RINCIAN RESERVASI")

    print(putih + "Nama Pemesan    : " + nama)
    print(putih + "Tipe Kamar      : " + kuning + nama_kamar)
    print(putih + "Lama Menginap   : " + str(malam) + " malam")
    print(putih + "Harga per Malam : " + rupiah(harga))
    print(putih + "Tanggal Check-in: " + tanggal_checkin.strftime("%d-%m-%Y"))
    print(putih + "Tanggal Check-out: " + tanggal_checkout.strftime("%d-%m-%Y"))

    pemisah()

    print(putih + "TOTAL PEMBAYARAN: " + hijau + tebal + rupiah(total))

    pemisah()

    konfirmasi = input_konfirmasi(
        kuning + "Lanjutkan reservasi? (iya/tidak): " + putih
    )

    if konfirmasi == "tidak":
        pesan_error("Reservasi dibatalkan.")
        return

    judul("METODE PEMBAYARAN")

    print(hijau + " [1] " + putih + "Pembayaran Tunai")
    print(biru + " [2] " + putih + "Transfer Bank")

    metode = input_angka(kuning + "\nPilih metode pembayaran: " + putih, 1, 2)

    if metode == 1:
        jumlah_dibayar, kembalian = pembayaran_tunai(total)
        nama_metode = "Tunai"

    else:
        jumlah_dibayar, kembalian = pembayaran_transfer(total)
        nama_metode = "Transfer BCA"

    kode = "R00" + str(nomor)

    data = {
        "kode": kode,
        "nama": nama,
        "kamar": nama_kamar,
        "malam": malam,
        "harga": harga,
        "total": total,
        "metode": nama_metode,
        "jumlah_dibayar": jumlah_dibayar,
        "kembalian": kembalian,
        "tanggal": waktu_sekarang(),
        "tanggal_checkin": tanggal_checkin,
        "tanggal_checkout": tanggal_checkout,
        "status": "Belum Check-in",
        "index_kamar": index
    }

    reservasi.append(data)

    stok[index] -= 1
    nomor += 1

    bukti_pembayaran(data)


# ================= DATA RESERVASI =================

def tampilkan_reservasi():
    judul("DATA RESERVASI HOTEL")

    if len(reservasi) == 0:
        pesan_error("Belum ada data reservasi.")
        return

    for data in reservasi:
        print()
        print(biru + "┌" + "─" * 62 + "┐")
        print(biru + "│ " + kuning + tebal + "INFORMASI RESERVASI".center(60) + biru + "│")
        print(biru + "├" + "─" * 62 + "┤")

        print(putih + "  Kode Reservasi   : " + kuning + data["kode"])
        print(putih + "  Nama Pemesan     : " + data["nama"])
        print(putih + "  Tipe Kamar       : " + data["kamar"])
        print(putih + "  Lama Menginap    : " + str(data["malam"]) + " malam")
        print(putih + "  Total Tagihan    : " + hijau + rupiah(data["total"]))
        print(putih + "  Metode Bayar     : " + data["metode"])
        print(putih + "  Jumlah Dibayar   : " + rupiah(data["jumlah_dibayar"]))
        print(putih + "  Kembalian        : " + kuning + rupiah(data["kembalian"]))
        print(putih + "  Tanggal Pesan    : " + data["tanggal"])

        print(putih + "  Jadwal Check-in  :",
              data["tanggal_checkin"].strftime("%d-%m-%Y"))

        print(putih + "  Jadwal Check-out :",
              data["tanggal_checkout"].strftime("%d-%m-%Y"))

        print(putih + "  Status           : " + kuning + tebal + data["status"])

        if "check_in" in data:
            print(putih + "  Waktu Check-in   : " + data["check_in"])

        if "check_out" in data:
            print(putih + "  Check-out Aktual : " + data["check_out"])

        print(biru + "└" + "─" * 62 + "┘")

    print()


# ================= CHECK-IN =================

def check_in():
    judul("CHECK-IN TAMU HOTEL")

    kode = input_teks("Masukkan kode reservasi: ").upper()

    for data in reservasi:
        if data["kode"] == kode:

            if data["status"] != "Belum Check-in":
                pesan_error("Reservasi tidak dapat melakukan check-in!")
                return

            hari_ini = datetime.now().date()

            tanggal_checkin = data["tanggal_checkin"]
            tanggal_checkout = data["tanggal_checkout"]

            print(putih + "\nNama Tamu       :", data["nama"])
            print(putih + "Tipe Kamar      :", data["kamar"])
            print(putih + "Jadwal Check-in :",
                  tanggal_checkin.strftime("%d-%m-%Y"))
            print(putih + "Jadwal Check-out:",
                  tanggal_checkout.strftime("%d-%m-%Y"))

            if hari_ini < tanggal_checkin:
                pesan_error("CHECK-IN DITOLAK!")
                pesan_info("Anda belum memasuki tanggal Check-in.")
                print(putih + "Silakan datang pada tanggal:",
                      tanggal_checkin.strftime("%d-%m-%Y"))
                return

            elif hari_ini > tanggal_checkin:
                pesan_error("CHECK-IN DITOLAK!")
                pesan_info("Tanggal Check-in sudah terlewat.")
                print(putih + "Jadwal Check-in seharusnya:",
                      tanggal_checkin.strftime("%d-%m-%Y"))
                return

            data["status"] = "Sedang Menginap"
            data["check_in"] = waktu_sekarang()

            pesan_sukses("CHECK-IN BERHASIL!")
            pemisah()

            print(putih + "Nama Tamu       :", data["nama"])
            print(putih + "Tipe Kamar      :", data["kamar"])
            print(putih + "Tanggal Check-in :",
                  tanggal_checkin.strftime("%d-%m-%Y"))
            print(putih + "Tanggal Check-out:",
                  tanggal_checkout.strftime("%d-%m-%Y"))

            return

    pesan_error("Kode reservasi tidak ditemukan!")


# ================= CHECK-OUT =================

def check_out():
    judul("CHECK-OUT TAMU HOTEL")

    kode = input_teks("Masukkan kode reservasi: ").upper()

    for data in reservasi:
        if data["kode"] == kode:

            if data["status"] != "Sedang Menginap":
                pesan_error("Tamu belum melakukan check-in!")
                return

            tanggal_checkout = data["tanggal_checkout"]

            print(putih + "\nNama Tamu       :", data["nama"])
            print(putih + "Tipe Kamar      :", data["kamar"])
            print(putih + "Jadwal Check-in :",
                  data["tanggal_checkin"].strftime("%d-%m-%Y"))
            print(putih + "Jadwal Check-out:",
                  tanggal_checkout.strftime("%d-%m-%Y"))

            pesan_info("Masukkan tanggal Check-out aktual.")

            tanggal_aktual = input_tanggal_checkout(
                "Tanggal Check-out (DD-MM-YYYY): "
            )

            # Check-out tidak boleh dilakukan sebelum tanggal Check-in
            if tanggal_aktual < data["tanggal_checkin"]:
                pesan_error("CHECK-OUT DITOLAK!")
                pesan_info("Tanggal Check-out tidak boleh sebelum Check-in.")
                print(putih + "Tanggal Check-in:",
                      data["tanggal_checkin"].strftime("%d-%m-%Y"))
                return

            # Check-out lebih awal diperbolehkan, tetapi tidak boleh terlambat
            if tanggal_aktual > tanggal_checkout:
                pesan_error("CHECK-OUT DITOLAK!")
                pesan_info("Tanggal Check-out tidak boleh melewati jadwal.")
                print(putih + "Batas Check-out:",
                      tanggal_checkout.strftime("%d-%m-%Y"))
                return

            data["status"] = "Sudah Check-out"
            data["check_out"] = tanggal_aktual.strftime("%d-%m-%Y")

            stok[data["index_kamar"]] += 1

            pesan_sukses("CHECK-OUT BERHASIL!")
            pemisah()

            print(putih + "Nama Tamu       :", data["nama"])
            print(putih + "Tipe Kamar      :", data["kamar"])
            print(putih + "Jadwal Check-out:",
                  tanggal_checkout.strftime("%d-%m-%Y"))
            print(putih + "Check-out Aktual:",
                  tanggal_aktual.strftime("%d-%m-%Y"))

            pesan_info("Terima kasih telah menginap di HOTEL PARIYAMA.")

            return

    pesan_error("Kode reservasi tidak ditemukan!")


# ================= BATAL RESERVASI =================

def batal_reservasi():
    judul("PEMBATALAN RESERVASI")

    kode = input_teks("Masukkan kode reservasi: ").upper()

    for data in reservasi:
        if data["kode"] == kode:

            if data["status"] != "Belum Check-in":
                pesan_error("Reservasi tidak dapat dibatalkan!")
                return

            konfirmasi = input_konfirmasi(
                "Yakin ingin membatalkan reservasi? (iya/tidak): "
            )

            if konfirmasi == "tidak":
                pesan_info("Pembatalan dibatalkan.")
                return

            data["status"] = "Dibatalkan"
            stok[data["index_kamar"]] += 1

            pesan_sukses("Reservasi berhasil dibatalkan!")
            pesan_info("Pengembalian dana belum tersedia dalam program ini.")

            return

    pesan_error("Kode reservasi tidak ditemukan!")


# ================= LAPORAN HOTEL =================

def laporan_hotel():
    judul("LAPORAN HOTEL PARIYAMA")

    total_pendapatan = sum(
        data["total"] for data in reservasi
        if data["status"] != "Dibatalkan"
    )

    jumlah_reservasi = sum(
        1 for data in reservasi
        if data["status"] != "Dibatalkan"
    )

    total_kamar = sum(kapasitas_kamar)
    kamar_tersedia = sum(stok)
    kamar_terisi = total_kamar - kamar_tersedia

    print(biru + "┌" + "─" * 62 + "┐")
    print(biru + "│ " + kuning + tebal + "RINGKASAN HOTEL".center(60) + biru + "│")
    print(biru + "├" + "─" * 62 + "┤")

    print(putih + "  Total Pendapatan       : " + hijau + tebal + rupiah(total_pendapatan))
    print(putih + "  Jumlah Reservasi Aktif : " + str(jumlah_reservasi))

    pemisah()

    print(putih + "  Total Seluruh Kamar    : " + str(total_kamar))
    print(putih + "  Kamar Terisi           : " + kuning + str(kamar_terisi))
    print(putih + "  Kamar Tersedia         : " + hijau + str(kamar_tersedia))

    print(biru + "└" + "─" * 62 + "┘")


# ================= MENU UTAMA =================

while True:
    print()
    garis()
    print(biru + "║" + " " * 62 + "║")
    print(biru + "║" + kuning + tebal + "HOTEL PARIYAMA".center(62) + biru + "║")
    print(biru + "║" + putih + "SISTEM INFORMASI RESERVASI HOTEL".center(62) + biru + "║")
    print(biru + "║" + " " * 62 + "║")
    garis_bawah()

    print()
    print(kuning + tebal + "                 MENU UTAMA")
    pemisah()

    print(hijau + "  [1] " + putih + "Lihat Tipe Kamar")
    print(hijau + "  [2] " + putih + "Reservasi Kamar")
    print(hijau + "  [3] " + putih + "Data Reservasi")
    print(hijau + "  [4] " + putih + "Check-in")
    print(hijau + "  [5] " + putih + "Check-out")
    print(hijau + "  [6] " + putih + "Batal Reservasi")
    print(hijau + "  [7] " + putih + "Laporan Hotel")

    pemisah()

    print(merah + tebal + "  [0] Keluar dari Program")
    garis_bawah()

    menu = input_angka(kuning + "\n  Pilih menu: " + putih, 0, 7)

    if menu == 1:
        tampilkan_kamar()

    elif menu == 2:
        pesan_kamar()

    elif menu == 3:
        tampilkan_reservasi()

    elif menu == 4:
        check_in()

    elif menu == 5:
        check_out()

    elif menu == 6:
        batal_reservasi()

    elif menu == 7:
        laporan_hotel()

    elif menu == 0:
        judul("TERIMA KASIH")
        print(hijau + tebal + "Terima kasih telah menggunakan layanan HOTEL PARIYAMA.")
        break
