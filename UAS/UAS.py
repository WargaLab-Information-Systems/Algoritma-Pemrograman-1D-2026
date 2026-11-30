# SISTEM KEPEGAWAIAN DAN PENGGAJIAN BANK
from datetime import datetime # ini buat waktu sama tanggalan


HARI_KERJA = 22
TARIF_LEMBUR = 25000
PENGALI_LIBUR = 2
MAKS_JAM_LEMBUR = 4
BATAS_POTONGAN = 30
MAKS_LOGIN = 3


ADMIN = {"admin": "admin123"} # ini buat username sama pw admin

# ini buat data gaji
GOLONGAN = (
    ("I", "Staf", 3000000, 500000),
    ("II", "Senior", 4500000, 750000),
    ("III", "Supervisor", 6500000, 1250000),
    ("IV", "Manajer", 9000000, 2000000),
)


DEPARTEMEN = (
    "Keuangan",
    "Kredit",
    "Operasional",
)


# ini buat data pelanggaran pegawai
DAFTAR_PELANGGARAN = (
    ("Terlambat masuk", 50000),
    ("Tidak memakai seragam / ID card", 25000),
    ("Meninggalkan pekerjaan tanpa izin", 150000),
    ("Melanggar SOP kerja", 250000),
    ("Tidak menjaga keamanan area kerja", 100000),
)
 

pegawai = {}

pengajuan_lembur = []

riwayat = []


# buat mengubah angka menjadi format rupia
rupiah = lambda angka: "Rp" + f"{angka:,.0f}".replace(",", ".")


# buat mencatat aktivitas ke dalam riwayat
def catat(aktivitas):
    riwayat.append(aktivitas)


# buat nampilin garis pembatas
def tampil_garis(panjang=60, simbol="="):
    print(simbol * panjang)


# buat merapikan label dan nilai
def baris(label, nilai):
    print(f"{label:<30}: {nilai:>16}")



# buat validasi input teks
def baca_teks(pesan, wajib=True, harus_huruf=False):

    while True:
        try:
            nilai = input(pesan).strip()

            if wajib and nilai == "":
                print("Input tidak boleh kosong!")
                continue

            if harus_huruf and nilai and not any(
                huruf.isalpha() for huruf in nilai
            ):
                print("Input harus berupa teks/huruf, bukan angka saja!")
                continue

            return nilai

        except (ValueError, TypeError) as error:
            print("Terjadi kesalahan input:", error)

        except EOFError:
            print("Input tidak dapat dibaca. Silakan coba lagi.")



# buat validasi input angka
def baca_angka(pesan, minimum=0, maksimum=None):

    while True:
        try:
            teks = input(pesan).strip()

            if teks == "":
                print("Input angka tidak boleh kosong!")
                continue

            nilai = int(teks)

            if nilai < minimum:
                print(f"Angka minimal {minimum}!")
                continue

            if maksimum is not None and nilai > maksimum:
                print(f"Angka maksimal {maksimum}!")
                continue

            return nilai

        except ValueError:
            print("Input harus berupa angka bulat, bukan huruf atau teks!")

        except TypeError as error:
            print("Tipe input tidak sesuai:", error)

        except EOFError:
            print("Input tidak dapat dibaca. Silakan coba lagi.")



# buat validasi pin pegawai
def baca_pin(pesan):

    while True:
        pin = baca_teks(pesan)

        if len(pin) == 4 and pin.isdigit():
            return pin

        print("PIN harus terdiri dari tepat 4 angka!")



# buat validasi id pegawai
def baca_id_pegawai(pesan):

    while True:
        id_peg = baca_teks(pesan)

        if len(id_peg) == 6 and id_peg.isdigit():
            return id_peg

        print("ERROR: ID pegawai harus tepat 6 angka!")



# buat validasi pilihan (menu)
def baca_pilihan(pesan, pilihan_valid):

    pilihan_valid = tuple(str(p) for p in pilihan_valid)

    while True:
        pilihan = baca_teks(pesan)

        if pilihan in pilihan_valid:
            return pilihan

        print("Pilihan tidak tersedia. Pilih:", ", ".join(pilihan_valid))



# buat validasi tanggal
def baca_tanggal(pesan):

    while True:
        try:
            tanggal = input(pesan).strip()

            datetime.strptime(tanggal, "%d-%m-%Y")

            return tanggal

        except ValueError:
            print(
                "Tanggal tidak valid. Gunakan DD-MM-YYYY "
                "(contoh: 25-11-2026)."
            )

        except TypeError as error:
            print("Tipe input tidak sesuai:", error)

        except EOFError:
            print("Input tidak dapat dibaca. Silakan coba lagi.")




# buat cari informasi golongan
def cari_golongan(kode):

    for gol, jabatan, gaji, tunjangan in GOLONGAN:

        if gol == kode:
            return jabatan, gaji, tunjangan

    return None


# buat menampilkan departemen
def baca_departemen(pesan="Departemen: "):

    daftar = list(DEPARTEMEN)

    print("\nDepartemen tersedia:")

    for nomor, nama_departemen in enumerate(daftar, start=1):
        print(f"{nomor}. {nama_departemen}")

    pilihan = baca_pilihan(
        pesan,
        [str(i) for i in range(1, len(daftar) + 1)]
    )

    return daftar[int(pilihan) - 1]


# buat memilih golongan secara bebas
def baca_golongan_sesuai_departemen(departemen=None):

    print("\nGolongan tersedia:")

    for nomor, g in enumerate(GOLONGAN, start=1):
        print(f"{nomor}. Golongan {g[0]} - {g[1]}")

    while True:
        pilihan = baca_pilihan(
            "Pilih nomor golongan: ",
            ["1", "2", "3", "4"]
        )

        return GOLONGAN[int(pilihan) - 1][0]


# buat nampilin daftar pegawai (read)
def lihat_pegawai():

    print("\n--- DAFTAR PEGAWAI ---")

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
        return

    tampil_garis(82)

    print(
        f"{'ID':<7}{'Nama':<15}{'Departemen':<15}"
        f"{'Jabatan':<13}{'Masa Kerja':<12}"
    )

    tampil_garis(82, "-")

    for id_peg, data in pegawai.items():

        jabatan = cari_golongan(data["golongan"])[0]

        print(
            f"{id_peg:<7}{data['nama']:<15}"
            f"{data['departemen']:<15}{jabatan:<13}"
            f"{data['masa_kerja']:<12}"
        )

    tampil_garis(82)

    print("Total pegawai:", len(pegawai))


 
# buat milih id pegawai dari daftar
def pilih_id_pegawai(pesan="Masukkan ID pegawai (6 angka): "):

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
        return None

    # buat menampilkan semua daftar pegawai
    lihat_pegawai()

    print("\nSilakan pilih ID pegawai dari daftar di atas.")

    id_peg = baca_id_pegawai(pesan)

    # buat memeriksa id apakah ada di daftar pegawai
    if id_peg not in pegawai:
        print("Pegawai dengan ID tersebut tidak ditemukan!")
        return None

    return id_peg



def jumlah_rekursif(daftar):

    if len(daftar) == 0:
        return 0

    return daftar[0] + jumlah_rekursif(daftar[1:])


# buat status kedispilinan
def status_disiplin(jumlah):

    if jumlah == 0:
        return "Baik"

    elif jumlah <= 2:
        return "Peringatan"

    elif jumlah <= 4:
        return "Surat Peringatan 1 (bonus hangus)"

    else:
        return "Surat Peringatan 2 (bonus hangus)"



# buat hitung upah lembur
def hitung_lembur(id_peg):

    jam_biasa = 0
    jam_libur = 0

    for p in pengajuan_lembur:

        if p["id_peg"] == id_peg and p["status"] == "Disetujui":

            if p["libur"]:
                jam_libur += p["jam"]

            else:
                jam_biasa += p["jam"]

    upah = (
        jam_biasa * TARIF_LEMBUR
        + jam_libur * TARIF_LEMBUR * PENGALI_LIBUR
    )

    return jam_biasa, jam_libur, upah


 
# buat hitung gaji pegawai
def hitung_gaji(id_peg):

    data = pegawai[id_peg]

    jabatan, gaji_pokok, tunjangan = cari_golongan(
        data["golongan"]
    )

    jam_biasa, jam_libur, upah_lembur = hitung_lembur(id_peg)

    jumlah_langgar = len(data["pelanggaran"])

    total_denda = 0

    for pel in data["pelanggaran"]:
        total_denda += pel["denda"]

    # buat hitung bonus masa kerja
    if data["masa_kerja"] >= 10:
        persen_bonus = 10

    elif data["masa_kerja"] >= 5:
        persen_bonus = 5

    elif data["masa_kerja"] >= 2:
        persen_bonus = 2

    else:
        persen_bonus = 0

    bonus_hangus = jumlah_langgar >= 3 and persen_bonus > 0

    if jumlah_langgar >= 3:
        persen_bonus = 0

    bonus = gaji_pokok * persen_bonus // 100

    # buat hitung potongan alpa
    total_alpa = sum(
        1 for a in data["absensi"]
        if a["status"] == "Alpa"
    )

    potongan_absen = (gaji_pokok // HARI_KERJA) * total_alpa


    # buat hitung gaji kotor
    gaji_kotor = max(
        0,
        gaji_pokok
        + tunjangan
        + bonus
        + upah_lembur
        - potongan_absen
    )

    # buat hitung pajak
    if gaji_kotor <= 5000000:
        persen_pajak = 0

    elif gaji_kotor <= 8000000:
        persen_pajak = 5

    else:
        persen_pajak = 10

    pajak = gaji_kotor * persen_pajak // 100


    # buat hitung potongan pelanggaran
    potongan_maks = gaji_kotor * BATAS_POTONGAN // 100

    if total_denda > potongan_maks:
        potongan_langgar = potongan_maks

    else:
        potongan_langgar = total_denda


    # buat hitung gaji bersih
    gaji_bersih = (
        gaji_kotor
        - pajak
        - potongan_langgar
    )

    return {
        "jabatan": jabatan,
        "gaji_pokok": gaji_pokok,
        "tunjangan": tunjangan,
        "persen_bonus": persen_bonus,
        "bonus": bonus,
        "bonus_hangus": bonus_hangus,
        "jam_biasa": jam_biasa,
        "jam_libur": jam_libur,
        "upah_lembur": upah_lembur,
        "jumlah_alpa": total_alpa,
        "potongan_absen": potongan_absen,
        "gaji_kotor": gaji_kotor,
        "persen_pajak": persen_pajak,
        "pajak": pajak,
        "jumlah_langgar": jumlah_langgar,
        "total_denda": total_denda,
        "potongan_langgar": potongan_langgar,
        "denda_tertahan": total_denda - potongan_langgar,
        "gaji_bersih": gaji_bersih,
    }



# buat cetak slip gaji pegawai
def cetak_slip(id_peg):

    data = pegawai[id_peg]
    g = hitung_gaji(id_peg)

    tampil_garis()

    print(f"SLIP GAJI: {data['nama']} ({id_peg})")
    print(f"Jabatan: {g['jabatan']}")

    tampil_garis()

    baris("Gaji pokok", rupiah(g["gaji_pokok"]))

    baris("Tunjangan jabatan", rupiah(g["tunjangan"]))

    if g["bonus_hangus"]:

        baris("Bonus masa kerja", "HANGUS")

    else:

        baris(
            f"Bonus masa kerja ({g['persen_bonus']}%)",
            rupiah(g["bonus"])
        )

    baris(
        f"Lembur biasa ({g['jam_biasa']} jam)",
        rupiah(g["jam_biasa"] * TARIF_LEMBUR)
    )

    baris(
        f"Lembur libur ({g['jam_libur']} jam)",
        rupiah(g["jam_libur"] * TARIF_LEMBUR * PENGALI_LIBUR)
    )

    baris(
        f"Potongan Alpa ({g['jumlah_alpa']} hari)",
        "-" + rupiah(g["potongan_absen"])
    )

    tampil_garis(60, "-")

    baris("Gaji kotor", rupiah(g["gaji_kotor"]))

    baris(
        f"Pajak ({g['persen_pajak']}%)",
        "-" + rupiah(g["pajak"])
    )

    baris(
        f"Pelanggaran ({g['jumlah_langgar']} kali)",
        "-" + rupiah(g["potongan_langgar"])
    )

    tampil_garis()

    baris("GAJI BERSIH", rupiah(g["gaji_bersih"]))

    tampil_garis()

    if g["denda_tertahan"] > 0:

        print(
            "Sisa denda tidak dipotong:",
            rupiah(g["denda_tertahan"])
        )

    print(
        "Status kedisiplinan:",
        status_disiplin(g["jumlah_langgar"])
    )



# buat nampilin daftar pengajuan lembur
def tampil_lembur(daftar):

    if len(daftar) == 0:
        print("Tidak ada data lembur.")
        return

    tampil_garis(78)

    print(
        f"{'No':<4}{'ID':<7}{'Tanggal':<13}"
        f"{'Jam':<6}{'Hari':<12}{'Status':<12}Alasan"
    )

    tampil_garis(78, "-")

    for p in daftar:

        hari = "Libur (x2)" if p["libur"] else "Kerja"

        print(
            f"{p['no']:<4}{p['id_peg']:<7}"
            f"{p['tanggal']:<13}{p['jam']:<6}"
            f"{hari:<12}{p['status']:<12}{p['alasan']}"
        )

    tampil_garis(78)



# buat login admin
def login_admin():

    print("\n--- LOGIN ADMIN ---")

    for percobaan in range(1, MAKS_LOGIN + 1):

        user = baca_teks("Username : ")
        sandi = baca_teks("Password : ")

        if user in ADMIN and ADMIN[user] == sandi:

            print("Login berhasil. Selamat datang Admin!")
            return True

        print(
            "Username/password salah.",
            "Sisa kesempatan:",
            MAKS_LOGIN - percobaan
        )

    print("Login gagal.")
    return False


# buat login pegawai
def login_pegawai():

    print("\n--- LOGIN PEGAWAI ---")

    if len(pegawai) == 0:
        print("Belum ada pegawai yang terdaftar.")
        return None

    for percobaan in range(1, MAKS_LOGIN + 1):

        id_peg = baca_id_pegawai("ID Pegawai (6 angka): ")
        pin = baca_pin("PIN        : ")

        if id_peg in pegawai:

            if pegawai[id_peg]["pin"] == pin:

                print(
                    "Login berhasil. Halo,",
                    pegawai[id_peg]["nama"]
                )

                return id_peg

        print(
            "ID/PIN salah.",
            "Sisa kesempatan:",
            MAKS_LOGIN - percobaan
        )

    print("Login gagal.")
    return None


# buat nambah pegawai (create)
def tambah_pegawai():

    print("\n--- TAMBAH PEGAWAI ---")


    lihat_pegawai()

    
    print("\n--- TAMBAH PEGAWAI BARU ---")

    
    id_baru = None

    for percobaan in range(1, MAKS_LOGIN + 1):

        id_input = baca_teks("ID Pegawai (6 angka): ")

        if len(id_input) != 6 or not id_input.isdigit():
            print("ID tidak valid! ID harus terdiri dari tepat 6 angka.")

        elif id_input in pegawai:
            print("ID sudah digunakan! Silakan masukkan ID yang berbeda.")

        else:
            id_baru = id_input
            break

        if percobaan < MAKS_LOGIN:
            print(f"Sisa kesempatan: {MAKS_LOGIN - percobaan}\n")

    if id_baru is None:
        print("Kesempatan memasukkan ID habis. Kembali ke menu admin.")
        return

    nama = baca_teks(
        "Nama             : ",
        harus_huruf=True
    ).title()

    pin = baca_pin("PIN (4 angka)    : ")

    departemen = baca_departemen("Pilih nomor departemen: ")

    golongan = baca_golongan_sesuai_departemen(departemen)

    print()

    masa_kerja = baca_angka("Masa kerja (thn) : ")

    pegawai[id_baru] = {
        "nama": nama,
        "pin": pin,
        "departemen": departemen,
        "golongan": golongan,
        "masa_kerja": masa_kerja,
        "absensi": [],
        "pelanggaran": []
    }

    catat(f"Tambah pegawai {id_baru} ({nama})")

    print("\nPegawai berhasil ditambahkan!")
    print("ID Pegawai :", id_baru)
    print("Nama       :", nama)

 
# buat cari daftar pegawai
def cari_pegawai():

    print("\n--- CARI PEGAWAI ---")

    id_cari = pilih_id_pegawai()

    if id_cari is None:
        return

    data = pegawai[id_cari]

    print("\n--- DETAIL PEGAWAI ---")

    print("ID         :", id_cari)
    print("Nama       :", data["nama"])
    print("Departemen :", data["departemen"])
    print("Golongan   :", data["golongan"])
    print("Jabatan    :", cari_golongan(data["golongan"])[0])
    print("Masa kerja :", data["masa_kerja"], "tahun")

    print(
        "Disiplin   :",
        status_disiplin(len(data["pelanggaran"]))
    )

 
# buat update data pegawai (update)
def ubah_pegawai():

    print("\n--- UBAH DATA PEGAWAI ---")

    id_peg = pilih_id_pegawai()

    if id_peg is None:
        return

    data = pegawai[id_peg]

    print("\nData lama:")

    print("1. Nama       :", data["nama"])
    print("2. Departemen :", data["departemen"])
    print("3. Golongan   :", data["golongan"])
    print("4. Masa kerja :", data["masa_kerja"])

    print("\nPilih data yang ingin diubah:")

    print("1. Nama")
    print("2. Departemen")
    print("3. Golongan")
    print("4. Masa kerja")
    print("5. Departemen dan golongan sekaligus")
    print("0. Batal")

    pilihan = baca_pilihan(
        "Pilihan: ",
        ["0", "1", "2", "3", "4", "5"]
    )

    if pilihan == "1":

        nama = baca_teks(
            "Nama baru: ",
            harus_huruf=True
        ).title()

        data["nama"] = nama

    elif pilihan == "2":

        dep = baca_departemen("Pilih nomor departemen baru: ")
        data["departemen"] = dep

    elif pilihan == "3":

        gol = baca_golongan_sesuai_departemen()
        data["golongan"] = gol

    elif pilihan == "5":

        dep_baru = baca_departemen(
            "Pilih nomor departemen baru: "
        )

        gol_baru = baca_golongan_sesuai_departemen()

        data["departemen"] = dep_baru
        data["golongan"] = gol_baru

    elif pilihan == "4":

        data["masa_kerja"] = baca_angka(
            "Masa kerja baru: "
        )

    elif pilihan == "0":

        print("Perubahan dibatalkan.")
        return

    catat(f"Ubah data pegawai {id_peg}")

    print("Data pegawai berhasil diperbarui!")


# buat hapus pegawai (delete)
def hapus_pegawai():

    print("\n--- HAPUS PEGAWAI ---")

    id_hapus = pilih_id_pegawai()

    if id_hapus is None:
        return

    nama = pegawai[id_hapus]["nama"]

    konfirmasi = baca_pilihan(
        f"Yakin ingin menghapus {nama}? (y/t): ",
        ["y", "t"]
    ).lower()

    if konfirmasi == "y":

        del pegawai[id_hapus]

        # buat hapus pengajuan lembur pegawai
        pengajuan_lembur[:] = [
            p for p in pengajuan_lembur
            if p["id_peg"] != id_hapus
        ]

        catat(f"Hapus pegawai {id_hapus} ({nama})")

        print("Data berhasil dihapus!")

    else:

        print("Penghapusan dibatalkan.")


# buat cetak slip gaji pegawai
def slip_admin():

    print("\n--- SLIP GAJI PEGAWAI ---")

    id_cari = pilih_id_pegawai()

    if id_cari is None:
        return

    cetak_slip(id_cari)

    catat(f"Admin cetak slip gaji {id_cari}")


# buat rekap penggajian
def rekap_gaji():

    print("\n--- REKAP PENGGAJIAN ---")

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
        return

    daftar_bersih = []

    tampil_garis(68)

    print(
        f"{'ID':<7}{'Nama':<12}"
        f"{'Gaji Kotor':>16}{'Pot.Langgar':>16}"
        f"{'Gaji Bersih':>17}"
    )

    tampil_garis(68, "-")

    for id_peg, data in pegawai.items():

        g = hitung_gaji(id_peg)

        daftar_bersih.append(g["gaji_bersih"])

        print(
            f"{id_peg:<7}{data['nama']:<12}"
            f"{rupiah(g['gaji_kotor']):>16}"
            f"{rupiah(g['potongan_langgar']):>16}"
            f"{rupiah(g['gaji_bersih']):>17}"
        )

    tampil_garis(68)

    total = jumlah_rekursif(daftar_bersih)

    rata = total // len(daftar_bersih)

    print("Total pengeluaran :", rupiah(total))
    print("Rata-rata gaji    :", rupiah(rata))

    tertinggi = max(
        pegawai,
        key=lambda k: hitung_gaji(k)["gaji_bersih"]
    )

    terendah = min(
        pegawai,
        key=lambda k: hitung_gaji(k)["gaji_bersih"]
    )

    print("Gaji tertinggi :", pegawai[tertinggi]["nama"])
    print("Gaji terendah  :", pegawai[terendah]["nama"])

    # Grafik gaji bersih
    print("\nGRAFIK GAJI BERSIH")

    for id_peg, data in pegawai.items():

        jumlah_bintang = (
            hitung_gaji(id_peg)["gaji_bersih"] // 1000000
        )

        print(f"{data['nama']:<12}|", end=" ")

        for _ in range(jumlah_bintang):
            print("*", end="")

        print()

    catat("Admin melihat rekap penggajian")



# buat kelola lembur
def kelola_lembur():

    print("\n--- KELOLA LEMBUR ---")

    tampil_lembur(pengajuan_lembur)

    menunggu = [
        p for p in pengajuan_lembur
        if p["status"] == "Menunggu"
    ]

    if len(menunggu) == 0:
        print("Tidak ada pengajuan menunggu.")
        return

    for p in menunggu:

        nama = pegawai[p["id_peg"]]["nama"]

        print(
            f"\n#{p['no']} {nama} - "
            f"{p['tanggal']} - {p['jam']} jam"
        )

        keputusan = baca_pilihan(
            "(s)etujui / (t)olak / (l)ewati: ",
            ["s", "t", "l"]
        ).lower()

        if keputusan == "s":

            p["status"] = "Disetujui"

            catat(f"Setujui lembur #{p['no']}")

            print("Lembur disetujui.")

        elif keputusan == "t":

            p["status"] = "Ditolak"

            catat(f"Tolak lembur #{p['no']}")

            print("Lembur ditolak.")

        else:

            print("Pengajuan dilewati.")



# buat catat pelanggaran
def catat_pelanggaran():

    print("\n--- CATAT PELANGGARAN ---")

    id_cari = pilih_id_pegawai()

    if id_cari is None:
        return

    print("\nJenis pelanggaran:")

    for nomor, (jenis, denda) in enumerate(
        DAFTAR_PELANGGARAN,
        start=1
    ):

        print(f"{nomor}. {jenis} - {rupiah(denda)}")

    pilihan = baca_angka(
        "Pilih nomor (0 = batal): "
    )

    if pilihan == 0:

        print("Dibatalkan.")
        return

    if pilihan > len(DAFTAR_PELANGGARAN):

        print("Pilihan tidak tersedia!")
        return

    jenis, denda = DAFTAR_PELANGGARAN[pilihan - 1]

    catatan = baca_teks(
        "Catatan singkat: ",
        wajib=False
    )

    pegawai[id_cari]["pelanggaran"].append({
        "jenis": jenis,
        "denda": denda,
        "catatan": catatan
    })

    jumlah = len(pegawai[id_cari]["pelanggaran"])

    catat(f"Pelanggaran {id_cari}: {jenis}")

    print("Pelanggaran berhasil dicatat!")
    print("Denda:", rupiah(denda))

    print(
        "Status disiplin:",
        status_disiplin(jumlah)
    )


# buat rekap pelanggaran pegawai
def lihat_pelanggaran_semua():

    print("\n--- REKAP PELANGGARAN ---")

    ada = False

    for id_peg, data in pegawai.items():

        if len(data["pelanggaran"]) > 0:

            ada = True

            print(
                f"\n{data['nama']} ({id_peg})"
            )

            for nomor, pel in enumerate(
                data["pelanggaran"],
                start=1
            ):

                print(
                    f"{nomor}. {pel['jenis']} - "
                    f"{rupiah(pel['denda'])}"
                )

    if not ada:
        print("Belum ada pelanggaran tercatat.")


# buat analisis data pake set
def analisis_set():

    print("\n--- ANALISIS PEGAWAI ---")

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
        return

    semua_dep = {
        data["departemen"]
        for data in pegawai.values()
    }

    print(
        "Departemen unik:",
        ", ".join(sorted(semua_dep))
    )

    for dep in sorted(semua_dep):

        anggota = [
            d["nama"]
            for d in pegawai.values()
            if d["departemen"] == dep
        ]

        print(
            f"{dep}: {len(anggota)} orang"
        )

    lembur = {
        i for i in pegawai
        if hitung_lembur(i)[0] + hitung_lembur(i)[1] > 0
    }

    langgar = {
        i for i, d in pegawai.items()
        if len(d["pelanggaran"]) > 0
    }

    print("\nPegawai lembur:", sorted(lembur))
    print("Pegawai melanggar:", sorted(langgar))

    print("Union:", sorted(lembur | langgar))
    print("Intersection:", sorted(lembur & langgar))
    print("Difference:", sorted(lembur - langgar))

    catat("Analisis set")


# buat cek statistik pegawai
def statistik_pegawai():

    print("\n--- STATISTIK PEGAWAI ---")

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
        return

    print("Total pegawai:", len(pegawai))

    # Menggunakan set untuk mendapatkan departemen unik
    daftar_departemen = {
        data["departemen"]
        for data in pegawai.values()
    }

    print("Jumlah departemen:", len(daftar_departemen))

    print("\nJumlah pegawai per departemen:")

    for departemen in sorted(daftar_departemen):

        jumlah = sum(
            1 for data in pegawai.values()
            if data["departemen"] == departemen
        )

        print(f"- {departemen}: {jumlah} orang")

    print("\nJumlah pegawai per golongan:")

    for golongan, jabatan, gaji, tunjangan in GOLONGAN:

        jumlah = sum(
            1 for data in pegawai.values()
            if data["golongan"] == golongan
        )

        print(
            f"- Golongan {golongan} ({jabatan}): "
            f"{jumlah} orang"
        )

    catat("Admin melihat statistik pegawai")


# buat cek riwayat aktivitas
def lihat_riwayat():

    print("\n--- RIWAYAT AKTIVITAS ---")

    if len(riwayat) == 0:
        print("Belum ada aktivitas.")
        return

    for nomor, aktivitas in enumerate(
        riwayat[-8:],
        start=1
    ):

        print(f"{nomor}. {aktivitas}")


STATUS_ABSENSI = (
    "Hadir",
    "Izin",
    "Sakit",
    "Terlambat",
    "Alpa"
)


# buat catat absensi pegawai
def catat_absensi():

    print("\n--- CATAT ABSENSI PEGAWAI ---")

    id_peg = pilih_id_pegawai(
        "Masukkan ID pegawai (6 angka): "
    )

    if id_peg is None:
        return

    tanggal = baca_tanggal(
        "Tanggal absensi (DD-MM-YYYY): "
    )

    if any(
        a["tanggal"] == tanggal
        for a in pegawai[id_peg]["absensi"]
    ):

        print(
            "Absensi pegawai pada tanggal tersebut "
            "sudah tercatat!"
        )

        return

    print("\nStatus absensi:")

    for nomor, status in enumerate(
        STATUS_ABSENSI,
        start=1
    ):

        print(f"{nomor}. {status}")

    pilihan = baca_pilihan(
        "Pilih status: ",
        [
            str(i)
            for i in range(1, len(STATUS_ABSENSI) + 1)
        ]
    )

    status = STATUS_ABSENSI[int(pilihan) - 1]

    keterangan = baca_teks(
        "Keterangan (boleh dikosongkan): ",
        wajib=False
    )

    pegawai[id_peg]["absensi"].append({
        "tanggal": tanggal,
        "status": status,
        "keterangan": keterangan
    })

    catat(
        f"Admin mencatat absensi {id_peg}: "
        f"{status} ({tanggal})"
    )

    print(
        f"Absensi {status} berhasil dicatat "
        f"untuk {pegawai[id_peg]['nama']}."
    )


# buat rekap absensi semua pegawai
def rekap_absensi():

    print("\n--- REKAP ABSENSI PEGAWAI ---")

    if not pegawai:
        print("Belum ada data pegawai.")
        return

    for id_peg, data in pegawai.items():

        print(
            f"\n{data['nama']} ({id_peg}) "
            f"- {data['departemen']}"
        )

        if not data["absensi"]:

            print("Belum ada data absensi.")
            continue

        hitungan = {
            status: 0
            for status in STATUS_ABSENSI
        }

        for a in data["absensi"]:
            hitungan[a["status"]] += 1

        for status in STATUS_ABSENSI:

            print(
                f"{status:<12}: {hitungan[status]}"
            )

        for a in sorted(
            data["absensi"],
            key=lambda x: datetime.strptime(
                x["tanggal"],
                "%d-%m-%Y"
            )
        ):

            tambahan = (
                f" - {a['keterangan']}"
                if a["keterangan"]
                else ""
            )

            print(
                f"  {a['tanggal']}: "
                f"{a['status']}{tambahan}"
            )

    catat("Admin melihat rekap absensi")


# buat riwayat absensi pegawainya sendiri
def absensi_saya(id_peg):

    print("\n--- RIWAYAT ABSENSI SAYA ---")

    daftar = pegawai[id_peg]["absensi"]

    if not daftar:
        print("Belum ada catatan absensi.")
        return

    hitungan = {
        status: 0
        for status in STATUS_ABSENSI
    }

    for a in daftar:
        hitungan[a["status"]] += 1

    for status in STATUS_ABSENSI:

        print(
            f"{status:<12}: {hitungan[status]}"
        )

    print("\nRiwayat:")

    for a in sorted(
        daftar,
        key=lambda x: datetime.strptime(
            x["tanggal"],
            "%d-%m-%Y"
        )
    ):

        tambahan = (
            f" - {a['keterangan']}"
            if a["keterangan"]
            else ""
        )

        print(
            f"{a['tanggal']} - "
            f"{a['status']}{tambahan}"
        )



# buat dasbor admin
def dasbor_admin():

    while True:

        tampil_garis()

        print("       DASHBOARD ADMIN")

        tampil_garis()

        print(" 1. Tambah pegawai")
        print(" 2. Daftar pegawai")
        print(" 3. Cari pegawai")
        print(" 4. Catat absensi pegawai")
        print(" 5. Rekap absensi pegawai")
        print(" 6. Ubah data pegawai")
        print(" 7. Hapus pegawai")
        print(" 8. Cetak slip gaji")
        print(" 9. Rekap penggajian")
        print("10. Kelola lembur")
        print("11. Catat pelanggaran")
        print("12. Rekap pelanggaran")
        print("13. Analisis departemen")
        print("14. Statistik pegawai")
        print("15. Riwayat aktivitas")
        print(" 0. Logout")

        tampil_garis(60, "-")

        pilihan = baca_pilihan(
            "Pilih menu: ",
            [str(i) for i in range(16)]
        )

        if pilihan == "1":

            tambah_pegawai()

        elif pilihan == "2":

            lihat_pegawai()

        elif pilihan == "3":

            cari_pegawai()

        elif pilihan == "4":

            catat_absensi()

        elif pilihan == "5":

            rekap_absensi()

        elif pilihan == "6":

            ubah_pegawai()

        elif pilihan == "7":

            hapus_pegawai()

        elif pilihan == "8":

            slip_admin()

        elif pilihan == "9":

            rekap_gaji()

        elif pilihan == "10":

            kelola_lembur()

        elif pilihan == "11":

            catat_pelanggaran()

        elif pilihan == "12":

            lihat_pelanggaran_semua()

        elif pilihan == "13":

            analisis_set()

        elif pilihan == "14":

            statistik_pegawai()

        elif pilihan == "15":

            lihat_riwayat()

        elif pilihan == "0":

            print("Admin logout.")
            break

        baca_teks(
            "\nTekan Enter untuk kembali...",
            wajib=False
        )


# buat liat profil pegawai 
def profil_saya(id_peg):

    data = pegawai[id_peg]

    print("\n--- PROFIL SAYA ---")

    print("ID         :", id_peg)
    print("Nama       :", data["nama"])
    print("Departemen :", data["departemen"])
    print(
        "Jabatan    :",
        cari_golongan(data["golongan"])[0]
    )

    print(
        "Masa kerja :",
        data["masa_kerja"],
        "tahun"
    )

    print(
        "Disiplin   :",
        status_disiplin(len(data["pelanggaran"]))
    )


# buat pegawai ajukan lembur
def ajukan_lembur(id_peg):

    print("\n--- AJUKAN LEMBUR ---")

    tanggal = baca_tanggal(
        "Tanggal (DD-MM-YYYY): "
    )

    jam = baca_angka(
        f"Jumlah jam (1-{MAKS_JAM_LEMBUR}): ",
        1
    )

    if jam > MAKS_JAM_LEMBUR:

        print("Maksimal 4 jam per pengajuan!")
        return

    libur = baca_pilihan(
        "Hari libur? (y/t): ",
        ["y", "t"]
    ).lower()

    alasan = baca_teks(
        "Alasan lembur: ",
        harus_huruf=True
    )

    nomor_baru = max(
        [p["no"] for p in pengajuan_lembur],
        default=0
    ) + 1

    pengajuan_lembur.append({
        "no": nomor_baru,
        "id_peg": id_peg,
        "tanggal": tanggal,
        "jam": jam,
        "libur": libur == "y",
        "alasan": alasan,
        "status": "Menunggu"
    })

    catat(
        f"{id_peg} mengajukan lembur #{nomor_baru}"
    )

    print(
        f"Pengajuan #{nomor_baru} berhasil dikirim!"
    )


# buat liat status lembur pegawai
def status_lembur_saya(id_peg):

    print("\n--- LEMBUR SAYA ---")

    milik_saya = [
        p for p in pengajuan_lembur
        if p["id_peg"] == id_peg
    ]

    tampil_lembur(milik_saya)

    jam_biasa, jam_libur, upah = hitung_lembur(id_peg)

    print("\nLembur disetujui:")

    print("Jam biasa :", jam_biasa)
    print("Jam libur :", jam_libur)
    print("Total upah:", rupiah(upah))


# buat cek pelanggaran pegawainya sendiri
def pelanggaran_saya(id_peg):

    print("\n--- CATATAN PELANGGARAN SAYA ---")

    daftar = pegawai[id_peg]["pelanggaran"]

    if len(daftar) == 0:

        print("Tidak ada pelanggaran. Pertahankan!")
        return

    total = 0

    for nomor, pel in enumerate(
        daftar,
        start=1
    ):

        print(
            f"{nomor}. {pel['jenis']} - "
            f"{rupiah(pel['denda'])}"
        )

        total += pel["denda"]

    print("Total denda:", rupiah(total))

    print(
        "Status:",
        status_disiplin(len(daftar))
    )


# buat ubah pin pegawai
def ubah_pin(id_peg):

    print()
    print("--- UBAH PIN ---")

    pin_lama_benar = pegawai[id_peg]["pin"]

    pin_lama_valid = False

    for percobaan in range(1, MAKS_LOGIN + 1):

        lama = input("PIN lama (4 angka): ").strip()

        if len(lama) != 4 or not lama.isdigit():
            print("PIN harus terdiri dari tepat 4 angka!")

        elif lama != pin_lama_benar:
            print("PIN lama salah!")

        else:
            pin_lama_valid = True
            break

        sisa = MAKS_LOGIN - percobaan

        if sisa > 0:
            print(f"Silakan coba lagi. Sisa percobaan: {sisa}\n")

    if not pin_lama_valid:
        print("Kesempatan memasukkan PIN lama habis.")
        print("Kembali ke portal pegawai.")
        return

    pin_baru_valid = False

    for percobaan in range(1, MAKS_LOGIN + 1):

        baru = input("PIN baru (4 angka): ").strip()

        if len(baru) != 4 or not baru.isdigit():
            print("PIN harus terdiri dari tepat 4 angka!")

        elif baru == pin_lama_benar:
            print("PIN baru tidak boleh sama dengan PIN lama!")

        else:
            pin_baru_valid = True
            break

        sisa = MAKS_LOGIN - percobaan

        if sisa > 0:
            print(f"Silakan masukkan PIN baru lagi. Sisa percobaan: {sisa}\n")

    if not pin_baru_valid:
        print("Kesempatan memasukkan PIN baru habis.")
        print("Kembali ke portal pegawai.")
        return

    pin_konfirmasi_valid = False

    for percobaan in range(1, MAKS_LOGIN + 1):

        konfirmasi = input("Masukkan ulang PIN baru (4 angka): ").strip()

        if len(konfirmasi) != 4 or not konfirmasi.isdigit():
            print("PIN harus terdiri dari tepat 4 angka!")

        elif konfirmasi != baru:
            print("Konfirmasi PIN tidak cocok!")

        else:
            pin_konfirmasi_valid = True
            break

        sisa = MAKS_LOGIN - percobaan

        if sisa > 0:
            print(
                f"Silakan masukkan ulang PIN baru. "
                f"Sisa percobaan: {sisa}\n"
            )

    if not pin_konfirmasi_valid:
        print("Kesempatan konfirmasi PIN habis.")
        print("Kembali ke portal pegawai.")
        return

    pegawai[id_peg]["pin"] = baru
    catat(f"{id_peg} mengubah PIN")

    print("PIN berhasil diubah!")


# buat menu portal pegawai
def portal_pegawai(id_peg):

    while True:

        tampil_garis()

        print(
            f"PORTAL PEGAWAI - "
            f"{pegawai[id_peg]['nama']}"
        )

        tampil_garis()

        print("1. Profil saya")
        print("2. Slip gaji saya")
        print("3. Ajukan lembur")
        print("4. Status lembur saya")
        print("5. Catatan pelanggaran saya")
        print("6. Ubah PIN")
        print("7. Riwayat absensi saya")
        print("0. Logout")

        tampil_garis(60, "-")

        pilihan = baca_pilihan(
            "Pilih menu: ",
            ["0", "1", "2", "3", "4", "5", "6", "7"]
        )

        if pilihan == "1":

            profil_saya(id_peg)

        elif pilihan == "2":

            cetak_slip(id_peg)

        elif pilihan == "3":

            ajukan_lembur(id_peg)

        elif pilihan == "4":

            status_lembur_saya(id_peg)

        elif pilihan == "5":

            pelanggaran_saya(id_peg)

        elif pilihan == "6":

            ubah_pin(id_peg)

        elif pilihan == "7":

            absensi_saya(id_peg)

        elif pilihan == "0":

            print("Anda telah logout.")
            break

        baca_teks(
            "\nTekan Enter untuk kembali...",
            wajib=False
        )


# menampilkan menu utama dan mengarahkan pengguna ke login admin, login pegawai, atau keluar program
def main():

    while True:

        tampil_garis()

        print("   SISTEM KEPEGAWAIAN DAN PENGGAJIAN BANK")

        tampil_garis()

        print("1. Login Admin")
        print("2. Login Pegawai")
        print("0. Keluar")

        tampil_garis(60, "-")

        pilihan = baca_pilihan(
            "Pilih menu: ",
            ["0", "1", "2"]
        )

        if pilihan == "1":

            if login_admin():
                dasbor_admin()

        elif pilihan == "2":

            id_login = login_pegawai()

            if id_login is not None:
                portal_pegawai(id_login)

        elif pilihan == "0":

            print("Terima kasih. Program selesai.")
            break


# buat jalanin program
if __name__ == "__main__":
    main()
