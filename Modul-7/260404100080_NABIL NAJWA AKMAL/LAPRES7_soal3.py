undangan = set()
webinar_a = set()
webinar_b = set()


def isi(himpunan, judul):
    pesan = "Masukkan " + judul + " (ketik selesai untuk berhenti): "
    nama = input(pesan)
    while nama != "selesai":
        himpunan.add(nama)
        nama = input(pesan)


isi(undangan, "nama undangan")
isi(webinar_a, "peserta Webinar A")
isi(webinar_b, "peserta Webinar B")

hadir = webinar_a | webinar_b
print("Semua peserta:", sorted(hadir))
print("Hadir di keduanya:", sorted(webinar_a & webinar_b))
print("Hanya hadir di salah satu:", sorted(webinar_a ^ webinar_b))
print("Undangan tidak hadir:", sorted(undangan - hadir))
