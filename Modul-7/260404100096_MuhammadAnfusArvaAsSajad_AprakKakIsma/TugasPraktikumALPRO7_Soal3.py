# tiga set kosong
undangan = set()
webinar_a = set()
webinar_b = set()

# ===== Input daftar undangan =====
print("=== DAFTAR UNDANGAN ===")
print("Ketik 'selesai' jika sudah.")
nama = input("Nama undangan: ").strip().title()
while nama.lower() != "selesai":
    if nama != "":
        undangan.add(nama)
    nama = input("Nama undangan: ").strip().title()

# ===== Input peserta Webinar A =====
print("\n=== PESERTA WEBINAR A ===")
print("Ketik 'selesai' jika sudah.")
nama = input("Nama peserta: ").strip().title()
while nama.lower() != "selesai":
    if nama != "":
        webinar_a.add(nama)
    nama = input("Nama peserta: ").strip().title()

# ===== Input peserta Webinar B =====
print("\n=== PESERTA WEBINAR B ===")
print("Ketik 'selesai' jika sudah.")
nama = input("Nama peserta: ").strip().title()
while nama.lower() != "selesai":
    if nama != "":
        webinar_b.add(nama)
    nama = input("Nama peserta: ").strip().title()

# ===== Operasi himpunan =====
semua_peserta = webinar_a | webinar_b       # gabungan (union)
hadir_keduanya = webinar_a & webinar_b      # irisan (intersection)
hanya_satu = webinar_a ^ webinar_b          # hanya di salah satu (symmetric difference)
tidak_hadir = undangan - semua_peserta      # undangan yang tidak hadir di mana pun (selisih)

# ===== Tampilkan hasil =====
print("\n=== HASIL ===")
print("Semua peserta kedua webinar      :", ", ".join(sorted(semua_peserta)) or "(tidak ada)")
print("Hadir di kedua webinar           :", ", ".join(sorted(hadir_keduanya)) or "(tidak ada)")
print("Hanya hadir di salah satu        :", ", ".join(sorted(hanya_satu)) or "(tidak ada)")
print("Undangan tidak hadir di keduanya :", ", ".join(sorted(tidak_hadir)) or "(tidak ada)")
print("Semua peserta kedua webinar      :", (semua_peserta))
