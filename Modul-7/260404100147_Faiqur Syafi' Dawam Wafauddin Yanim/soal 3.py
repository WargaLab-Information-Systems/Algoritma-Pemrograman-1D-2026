undangan = set()
webinar_a = set()
webinar_b = set()


print("--- Masukkan Daftar Undangan ---")
print("(Ketik 'selesai' dengan huruf kecil jika sudah)")
while True:
    nama = input("Masukkan nama undangan: ")
    if nama == "selesai":  
        break
    undangan.add(nama)


print("\n--- Masukkan Peserta Webinar A ---")
print("(Ketik 'selesai' dengan huruf kecil jika sudah)")
while True:
    nama = input("Masukkan peserta Webinar A: ")
    if nama == "selesai":  
        break
    webinar_a.add(nama)


print("\n--- Masukkan Peserta Webinar B ---")
print("(Ketik 'selesai' dengan huruf kecil jika sudah)")
while True:
    nama = input("Masukkan peserta Webinar B: ")
    if nama == "selesai":  
        break
    webinar_b.add(nama)


semua_peserta = webinar_a | webinar_b           
hadir_keduanya = webinar_a & webinar_b           
hanya_satu_webinar = webinar_a ^ webinar_b       
tidak_hadir = undangan - (webinar_a | webinar_b)  


pesan_semua = semua_peserta if semua_peserta else "Tidak ada"
pesan_keduanya = hadir_keduanya if hadir_keduanya else "Tidak ada"
pesan_satu_saja = hanya_satu_webinar if hanya_satu_webinar else "Tidak ada"
pesan_tidak_hadir = tidak_hadir if tidak_hadir else "Tidak ada"


print("\n=== HASIL ANALISIS PESERTA WEBINAR ===")
print("1. Semua peserta dari kedua webinar       :", pesan_semua)
print("2. Peserta yang hadir di keduanya         :", pesan_keduanya)
print("3. Peserta hanya di salah satu webinar    :", pesan_satu_saja)
print("4. Undangan yang tidak hadir sama sekali  :", pesan_tidak_hadir)