undangan = set()
webinar_A = set()
webinar_B = set()

jumlah = int(input("Masukkan jumlah undangan: "))

for i in range(jumlah):
    nama = input(f"Nama undangan ke-{i+1}: ")
    undangan.add(nama)

jumlah_A = int(input("Masukkan jumlah peserta Webinar A: "))

for i in range(jumlah_A):
    nama = input(f"Nama peserta ke-{i+1}: ")
    webinar_A.add(nama)

jumlah_B = int(input("Masukkan jumlah peserta Webinar B: "))

for i in range(jumlah_B):
    nama = input(f"Nama peserta ke-{i+1}: ")
    webinar_B.add(nama)

semua_peserta = webinar_A | webinar_B
kedua_webinar = webinar_A & webinar_B
satu_webinar = webinar_A ^ webinar_B
tidak_hadir = undangan - semua_peserta


print("\nSemua peserta dari kedua webinar:")
print(semua_peserta)

print("\nPeserta yang hadir di kedua webinar:")
print(kedua_webinar)

print("\nPeserta yang hanya hadir di salah satu webinar:")
print(satu_webinar)

print("\nUndangan yang tidak hadir di webinar mana pun:")
print(tidak_hadir)
