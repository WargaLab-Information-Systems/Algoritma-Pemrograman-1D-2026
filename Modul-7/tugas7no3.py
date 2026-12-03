
undangan = set()
webinarA = set()
webinarB = set()

jumlah = int(input("Masukkan jumlah undangan: "))
for i in range(jumlah):
    nama = input("Nama undangan: ")
    undangan.add(nama)

jumlah = int(input("Masukkan jumlah peserta Webinar A: "))
for i in range(jumlah):
    nama = input("Nama peserta: ")
    webinarA.add(nama)

jumlah = int(input("Masukkan jumlah peserta Webinar B: "))
for i in range(jumlah):
    nama = input("Nama peserta: ")
    webinarB.add(nama)


semua = webinarA | webinarB
keduanya = webinarA & webinarB
salah_satu = webinarA ^ webinarB
tidak_hadir = undangan - semua

print("=== HASIL WEBINAR ===")
print("Semua peserta:", semua)
print("Hadir di kedua webinar:", keduanya)
print("Hadir hanya di salah satu webinar:", salah_satu)
print("Undangan yang tidak hadir:", tidak_hadir)
