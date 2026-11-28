import time

lapangan = {
    "futsal 1": 120000,
    "futsal 2": 120000,
    "badminton 1": 50000,
    "badminton 2": 50000,
    "basket 1": 90000,
    "basket 2": 90000,
}
tier = {"silver": (5, 25000), "gold": (10, 30000), "platinum": (15, 35000)}
pelanggan = {}
anggota = {}
terisi = set()
riwayat = []
langganan = []
nomor = {"PLG": 0, "BKG": 0, "LGN": 0}
password = "Jokowi2026"
cooldown = 0
lebar = 60
garis = "=" * lebar
tipis = "-" * lebar
diskon = lambda t: 10 if t >= 200000 else 0
hari_ini = lambda: time.strftime("%Y-%m-%d")
waktu_sekarang = lambda: time.strftime("%d-%m-%Y %H:%M")
tampil = lambda t: t[8:] + "-" + t[5:7] + "-" + t[:4]


def rupiah(angka):
    return "Rp " + format(angka, ",").replace(",", ".")


def judul(teks):
    print()
    print(garis)
    print(teks.center(lebar))
    print(garis)


def hitung(harga, jam):
    return harga * jam


def jumlah(data, i=0):
    if i == len(data):
        return 0
    return data[i]["bayar"] + jumlah(data, i + 1)


def bulan_ini():
    sekarang = time.localtime()
    return sekarang.tm_year * 12 + sekarang.tm_mon


def nama_bulan(urutan):
    tahun = (urutan - 1) // 12
    return f"{urutan - tahun * 12:02d}/{tahun}"


def buat_kode(awalan):
    nomor[awalan] += 1
    return f"{awalan}-{nomor[awalan]:03d}"


def cari_pelanggan():
    kode = input("Kode pelanggan (kosong = pelanggan baru): ").upper().strip()
    if kode == "":
        nama = input("Nama pelanggan baru   : ").strip()
        if nama == "":
            print("\n[GAGAL] Nama pelanggan tidak boleh kosong")
            return None
        kode = buat_kode("PLG")
        pelanggan[kode] = nama
        print(f"[OK] Pelanggan baru terdaftar, kode: {kode}")
        print("Catat kode ini untuk booking berikutnya")
        return kode
    if kode not in pelanggan:
        print("\n[GAGAL] Kode pelanggan tidak ditemukan")
        print("Cek kode di menu 5 (Daftar pelanggan)")
        return None
    print(f"[OK] Pelanggan ditemukan: {pelanggan[kode].title()} ({kode})")
    return kode


def baca_tanggal(teks):
    isi = input(teks).strip()
    if isi == "":
        return hari_ini()
    try:
        return time.strftime("%Y-%m-%d", time.strptime(isi, "%d-%m-%Y"))
    except ValueError:
        return None


def status_member(kode):
    if kode not in anggota:
        return "bukan"
    if anggota[kode][1] < bulan_ini():
        return "habis"
    return "aktif"


def info_harga():
    judul("DAFTAR LAPANGAN DAN MEMBER")
    print(f"{'No':<4}{'Lapangan':<14}Harga per Jam")
    print(tipis)
    n = 0
    for nama, harga in lapangan.items():
        n += 1
        print(f"{n:<4}{nama.title():<14}{rupiah(harga)}")
    print(tipis)
    print("Diskon sewa 10% untuk total mulai Rp 200.000")
    print("Langganan member (per bulan):")
    for nama, data in tier.items():
        print(f"  - {nama.title():<10}diskon {data[0]:>2} %  {rupiah(data[1])}")
    print("Jam buka: 08.00 - 20.00")


def jadwal(tanggal=None):
    if tanggal is None:
        tanggal = baca_tanggal("Tanggal (dd-mm-yyyy, kosong = hari ini): ")
        if tanggal is None:
            print("\n[GAGAL] Format tanggal salah, contoh 27-11-2026")
            return
    judul("JADWAL LAPANGAN")
    print(f"Tanggal {tampil(tanggal)} | Jam buka 08.00 - 20.00")
    print("X = sudah dibooking | - = masih kosong")
    print(tipis)
    print("Lapangan".ljust(12), end="")
    for jam in range(8, 20):
        print(str(jam).ljust(3), end="")
    print()
    print(tipis)
    for nama in lapangan:
        print(nama.title().ljust(12), end="")
        for jam in range(8, 20):
            print(("X" if (tanggal, nama, jam) in terisi else "-").ljust(3), end="")
        print()
    print(tipis)


def daftar_member():
    judul("LANGGANAN MEMBER")
    print("Pilihan tier (harga per bulan):")
    for nama, data in tier.items():
        print(f"  - {nama.title():<10}diskon {data[0]:>2} %  {rupiah(data[1])}")
    print(tipis)
    kode = cari_pelanggan()
    if kode is None:
        return
    pilih = input("Tier                  : ").lower()
    try:
        bulan = int(input("Lama langganan (bulan): "))
        persen, harga = tier[pilih]
    except ValueError:
        print("\n[GAGAL] Lama langganan harus berupa angka")
        return
    except KeyError:
        print("\n[GAGAL] Tier tidak ditemukan")
        print("Pilih salah satu: silver, gold, platinum")
        return
    if bulan < 1:
        print("\n[GAGAL] Minimal langganan 1 bulan")
        return
    total = harga * bulan
    print(f"\nTotal langganan : {rupiah(total)}")
    if input("Bayar sekarang? (y/n): ").lower() != "y":
        print("[BATAL] Langganan dibatalkan")
        return
    mulai = bulan_ini()
    if status_member(kode) == "aktif":
        mulai = anggota[kode][1] + 1
    habis = mulai + bulan - 1
    anggota[kode] = (pilih, habis)
    kode_lgn = buat_kode("LGN")
    waktu = waktu_sekarang()
    langganan.append({
        "kode": kode_lgn, "pelanggan": kode, "nama": pelanggan[kode],
        "tier": pilih, "bulan": bulan, "bayar": total,
        "tanggal": hari_ini(), "waktu": waktu,
    })
    judul("STRUK LANGGANAN MEMBER")
    print(f"Kode langganan  : {kode_lgn}")
    print(f"Kode pelanggan  : {kode}")
    print(f"Pelanggan       : {pelanggan[kode].title()}")
    print(f"Waktu transaksi : {waktu}")
    print(tipis)
    print(f"Tier            : {pilih.title()} ({persen} %)")
    print(f"Lama langganan  : {bulan} bulan")
    print(f"Harga per bulan : {rupiah(harga)}")
    print(f"Berlaku sampai  : {nama_bulan(habis)}")
    print(tipis)
    print(f"TOTAL BAYAR     : {rupiah(total)}")
    print(garis)
    print("Langganan aktif, diskon otomatis saat booking!")


def booking():
    info_harga()
    judul("FORM BOOKING LAPANGAN")
    kode_pel = cari_pelanggan()
    if kode_pel is None:
        return
    nama = pelanggan[kode_pel]
    status = status_member(kode_pel)
    persen_member = 0
    kartu = "Bukan member"
    if status == "aktif":
        tipe = anggota[kode_pel][0]
        persen_member = tier[tipe][0]
        kartu = tipe.title()
        print(f"[MEMBER] {kartu} aktif, diskon member {persen_member} %")
    elif status == "habis":
        kartu = "Kadaluarsa"
        print("[INFO] Langganan sudah habis, perpanjang di menu 3")
    else:
        print("[INFO] Belum jadi member, daftarkan di menu 3 untuk dapat diskon")
    print("Format tanggal: dd-mm-yyyy (kosong = hari ini)")
    tanggal = baca_tanggal("Tanggal main        : ")
    if tanggal is None:
        print("\n[GAGAL] Format tanggal salah, contoh 27-11-2026")
        return
    if tanggal < hari_ini():
        print("\n[GAGAL] Tanggal sudah lewat")
        print(f"Hari ini {tampil(hari_ini())}, pilih hari ini atau setelahnya")
        return
    jadwal(tanggal)
    daftar = list(lapangan)
    try:
        nomor_lap = int(input(f"\nNomor lapangan (1-{len(daftar)}): "))
        mulai = int(input("Jam mulai (8-19)    : "))
        durasi = int(input("Durasi (jam)        : "))
    except ValueError:
        print("\n[GAGAL] Nomor lapangan, jam mulai, dan durasi harus angka")
        return
    if nomor_lap < 1 or nomor_lap > len(daftar):
        print("\n[GAGAL] Nomor lapangan tidak ada")
        return
    jenis = daftar[nomor_lap - 1]
    harga = lapangan[jenis]
    pakai = set()
    for j in range(mulai, mulai + durasi):
        pakai.add((tanggal, jenis, j))
    if mulai < 8 or durasi < 1 or mulai + durasi > 20 or terisi & pakai:
        print("\n[GAGAL] Jadwal tidak tersedia")
        print("Cek jam kosong pada tabel jadwal lalu coba lagi")
        return
    terisi.update(pakai)
    total = hitung(harga, durasi)
    persen = diskon(total) + persen_member
    potongan = total * persen // 100
    bayar = total - potongan
    kode_bkg = buat_kode("BKG")
    waktu = waktu_sekarang()
    riwayat.append({
        "kode": kode_bkg, "pelanggan": kode_pel, "nama": nama,
        "lapangan": jenis, "tanggal": tanggal, "mulai": mulai,
        "durasi": durasi, "persen": persen, "bayar": bayar, "waktu": waktu,
    })
    judul("STRUK BOOKING")
    print(f"Kode booking   : {kode_bkg}")
    print(f"Kode pelanggan : {kode_pel}")
    print(f"Pelanggan      : {nama.title()}")
    print(f"Waktu pesan    : {waktu}")
    print(tipis)
    print(f"Lapangan       : {jenis.title()}")
    print(f"Tanggal main   : {tampil(tanggal)}")
    print(f"Jam main       : {mulai:02d}.00 - {mulai + durasi:02d}.00")
    print(f"Durasi         : {durasi} jam")
    print(f"Harga per jam  : {rupiah(harga)}")
    print(tipis)
    print(f"Subtotal       : {rupiah(total)}")
    print(f"Diskon sewa    : {diskon(total)} %")
    print(f"Status member  : {kartu}")
    print(f"Diskon member  : {persen_member} %")
    print(f"Total diskon   : {persen} % (-{rupiah(potongan)})")
    print(tipis)
    print(f"TOTAL BAYAR    : {rupiah(bayar)}")
    print(garis)
    print("Booking berhasil, jadwal sudah dikunci!")


def lihat_riwayat():
    judul("RIWAYAT BOOKING")
    if not riwayat:
        print("Belum ada booking masuk")
        return
    print(f"{'Kode':<9}{'Pelanggan':<11}{'Lapangan':<12}{'Tanggal':<11}{'Jam':<7}Bayar")
    print(tipis)
    for r in riwayat:
        jam = f"{r['mulai']:02d}-{r['mulai'] + r['durasi']:02d}"
        print(f"{r['kode']:<9}{r['nama'].title():<11}{r['lapangan'].title():<12}{tampil(r['tanggal']):<11}{jam:<7}{rupiah(r['bayar'])}")
        print(f"         {r['pelanggan']} | dipesan {r['waktu']} | diskon {r['persen']} %")
    print(tipis)
    print(f"Jumlah booking : {len(riwayat)}")


def lihat_pelanggan():
    judul("DAFTAR PELANGGAN")
    if not pelanggan:
        print("Belum ada pelanggan terdaftar")
        return
    print(f"{'Kode':<9}{'Nama':<16}{'Member':<11}Booking")
    print(tipis)
    for kode, nama in pelanggan.items():
        banyak = 0
        for r in riwayat:
            if r["pelanggan"] == kode:
                banyak += 1
        tipe = "-"
        if status_member(kode) == "aktif":
            tipe = anggota[kode][0].title()
        print(f"{kode:<9}{nama.title():<16}{tipe:<11}{banyak} kali")
    print(tipis)
    print(f"Jumlah pelanggan : {len(pelanggan)}")


def ringkasan():
    judul("RINGKASAN STATISTIK")
    hari = 0
    for r in riwayat:
        if r["tanggal"] == hari_ini():
            hari += 1
    aktif = 0
    for kode in anggota:
        if status_member(kode) == "aktif":
            aktif += 1
    print(f"Jumlah booking      : {len(riwayat)}")
    print(f"Booking hari ini    : {hari}")
    print(f"Pelanggan terdaftar : {len(pelanggan)} orang")
    print(f"Total jam dibooking : {len(terisi)} jam")
    print(f"Member aktif        : {aktif} dari {len(anggota)}")
    print(tipis)
    print("Pemakaian per lapangan")
    terlaris = "-"
    tertinggi = 0
    for nama in lapangan:
        n = 0
        for t, l, j in terisi:
            if l == nama:
                n += 1
        print(f"{nama.title():<14}{'#' * min(n, 30)} {n} jam")
        if n > tertinggi:
            tertinggi = n
            terlaris = nama.title()
    print(tipis)
    print(f"Lapangan terlaris   : {terlaris}")


def laporan(nama_laporan, awal, akhir):
    data_sewa = []
    for r in riwayat:
        if awal <= r["tanggal"] <= akhir:
            data_sewa.append(r)
    data_member = []
    for m in langganan:
        if awal <= m["tanggal"] <= akhir:
            data_member.append(m)
    dari_sewa = jumlah(data_sewa)
    dari_member = jumlah(data_member)
    try:
        rata = dari_sewa // len(data_sewa)
    except ZeroDivisionError:
        rata = 0
    judul("PENDAPATAN " + nama_laporan)
    print(f"Pendapatan sewa lapangan : {rupiah(dari_sewa)}")
    print(f"  dari {len(data_sewa)} booking, rata-rata {rupiah(rata)}")
    print(f"Pendapatan langganan     : {rupiah(dari_member)}")
    print(f"  dari {len(data_member)} transaksi")
    print(tipis)
    print("Pendapatan sewa per lapangan")
    for nama in lapangan:
        total = 0
        for r in data_sewa:
            if r["lapangan"] == nama:
                total += r["bayar"]
        print(f"  {nama.title():<14}{rupiah(total)}")
    print(tipis)
    print(f"TOTAL PENDAPATAN         : {rupiah(dari_sewa + dari_member)}")


def menu_pendapatan():
    while True:
        judul("LAPORAN PENDAPATAN")
        print("1. Harian")
        print("2. Mingguan (7 hari terakhir)")
        print("3. Bulanan")
        print("4. Total semua")
        print("5. Kembali")
        print(tipis)
        pilih = input("Pilih laporan (1-5): ")
        if pilih in ("1", "2", "3"):
            ref = baca_tanggal("Tanggal acuan (dd-mm-yyyy, kosong = hari ini): ")
            if ref is None:
                print("\n[GAGAL] Format tanggal salah, contoh 27-11-2026")
            elif pilih == "1":
                laporan(f"HARIAN {tampil(ref)}", ref, ref)
            elif pilih == "2":
                detik = time.mktime(time.strptime(ref + " 12", "%Y-%m-%d %H")) - 6 * 86400
                awal = time.strftime("%Y-%m-%d", time.localtime(detik))
                laporan(f"MINGGUAN {tampil(awal)} s/d {tampil(ref)}", awal, ref)
            else:
                laporan(f"BULANAN {ref[5:7]}/{ref[:4]}", ref[:7] + "-01", ref[:7] + "-31")
        elif pilih == "4":
            laporan("TOTAL SEMUA", "0000-00-00", "9999-99-99")
        elif pilih == "5":
            break
        else:
            print("\n[!] Pilihan tidak valid, pilih angka 1 sampai 5")


def hapus_booking():
    lihat_riwayat()
    if not riwayat:
        return
    kode = input("\nKode booking yang dihapus: ").upper().strip()
    data = None
    for r in riwayat:
        if r["kode"] == kode:
            data = r
    if data is None:
        print("[GAGAL] Kode booking tidak ditemukan")
        return
    if input(f"Hapus booking {kode} atas nama {data['nama'].title()}? (y/n): ").lower() != "y":
        print("[BATAL] Booking tidak dihapus")
        return
    for j in range(data["mulai"], data["mulai"] + data["durasi"]):
        terisi.discard((data["tanggal"], data["lapangan"], j))
    riwayat.remove(data)
    print("[OK] Booking dihapus, jadwal kembali kosong")
    print(f"Pendapatan berkurang {rupiah(data['bayar'])}")


def lihat_anggota():
    judul("DAFTAR MEMBER")
    if not anggota:
        print("Belum ada member terdaftar")
        return
    print(f"{'Kode':<9}{'Nama':<13}{'Tier':<10}{'Sampai':<9}Status")
    print(tipis)
    for kode, data in anggota.items():
        print(f"{kode:<9}{pelanggan[kode].title():<13}{data[0].title():<10}{nama_bulan(data[1]):<9}{status_member(kode).title()}")
    print(tipis)
    print(f"Jumlah member : {len(anggota)}")


def hapus_anggota():
    lihat_anggota()
    if not anggota:
        return
    kode = input("\nKode pelanggan member yang dihapus: ").upper().strip()
    if kode not in anggota:
        print("[GAGAL] Member tidak ditemukan")
        return
    if input(f"Hapus member {pelanggan[kode].title()} ({kode})? (y/n): ").lower() != "y":
        print("[BATAL] Member tidak dihapus")
        return
    del anggota[kode]
    print("[OK] Member dihapus")


def ubah_harga():
    info_harga()
    daftar = list(lapangan)
    try:
        nomor_lap = int(input(f"\nNomor lapangan yang diubah (1-{len(daftar)}): "))
        baru = int(input("Harga baru per jam   : Rp "))
    except ValueError:
        print("[GAGAL] Nomor dan harga harus berupa angka")
        return
    if nomor_lap < 1 or nomor_lap > len(daftar):
        print("[GAGAL] Nomor lapangan tidak ada")
        return
    if baru < 1:
        print("[GAGAL] Harga harus lebih dari 0")
        return
    nama = daftar[nomor_lap - 1]
    lama = lapangan[nama]
    lapangan[nama] = baru
    print(f"[OK] Harga {nama.title()}: {rupiah(lama)} -> {rupiah(baru)}")


def menu_superadmin():
    while True:
        judul("DASHBOARD SUPERADMIN")
        print("Akses khusus data sensitif".center(lebar))
        print(tipis)
        print("1. Ringkasan statistik")
        print("2. Laporan pendapatan")
        print("3. Daftar booking")
        print("4. Hapus booking (pelanggan batal)")
        print("5. Daftar member")
        print("6. Hapus member")
        print("7. Ubah harga lapangan")
        print("8. Logout")
        print(tipis)
        pilih = input("Pilih menu superadmin (1-8): ")
        if pilih == "1":
            ringkasan()
        elif pilih == "2":
            menu_pendapatan()
        elif pilih == "3":
            lihat_riwayat()
        elif pilih == "4":
            hapus_booking()
        elif pilih == "5":
            lihat_anggota()
        elif pilih == "6":
            hapus_anggota()
        elif pilih == "7":
            ubah_harga()
        elif pilih == "8":
            print("\n[OK] Logout berhasil, kembali ke menu admin")
            break
        else:
            print("\n[!] Pilihan tidak valid, pilih angka 1 sampai 8")


def superadmin():
    global cooldown
    judul("LOGIN SUPERADMIN")
    print("Area khusus data sensitif".center(lebar))
    for i in range(3):
        if input("Password superadmin: ") == password:
            cooldown = 0
            print("[OK] Login berhasil, selamat datang superadmin")
            menu_superadmin()
            return
        print(f"[SALAH] Password salah, sisa {2 - i} kesempatan")
    cooldown += 15
    print(f"\n[TERKUNCI] Gagal 3 kali, tunggu {cooldown} detik")
    for s in range(cooldown, 0, -1):
        print(f"\rSisa waktu: {s:02d} detik", end="", flush=True)
        time.sleep(1)
    print("\nCooldown selesai, silakan coba lagi")


judul("SISTEM SEWA LAPANGAN OLAHRAGA")
print("PANEL ADMIN".center(lebar))
print("Futsal | Badminton | Basket (masing-masing 2 lapangan)".center(lebar))
print("Buka setiap hari 08.00 - 20.00".center(lebar))

while True:
    print()
    print(garis)
    print("MENU ADMIN".center(lebar))
    print(garis)
    print("1. Lihat jadwal lapangan")
    print("2. Booking/Sewa lapangan")
    print("3. Daftar / perpanjang member")
    print("4. Riwayat booking")
    print("5. Daftar pelanggan")
    print("6. Dashboard superadmin")
    print("7. Keluar")
    print(tipis)
    pilih = input("Pilih menu (1-7): ")
    if pilih == "1":
        jadwal()
    elif pilih == "2":
        booking()
    elif pilih == "3":
        daftar_member()
    elif pilih == "4":
        lihat_riwayat()
    elif pilih == "5":
        lihat_pelanggan()
    elif pilih == "6":
        superadmin()
    elif pilih == "7":
        judul("TERIMA KASIH")
        print("Sampai jumpa lagi!".center(lebar))
        break
    else:
        print("\n[!] Pilihan tidak valid, pilih angka 1 sampai 7")
