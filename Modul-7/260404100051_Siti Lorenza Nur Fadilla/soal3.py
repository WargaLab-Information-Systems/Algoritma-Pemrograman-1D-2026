
undangan = set()
webinar_a = set()
webinar_b = set()

undangan.add(input("Nama undangan 1: "))
undangan.add(input("Nama undangan 2: "))
undangan.add(input("Nama undangan 3: "))
undangan.add(input("Nama undangan 4: "))

webinar_a.add(input("Peserta Webinar A 1: "))
webinar_a.add(input("Peserta Webinar A 2: "))

webinar_b.add(input("Peserta Webinar B 1: "))
webinar_b.add(input("Peserta Webinar B 2: "))

print("=== HASIL WEBINAR ===")
print("Semua peserta:", webinar_a | webinar_b)
print("Hadir di keduanya:", webinar_a & webinar_b)
print("Hanya di salah satu:", webinar_a ^ webinar_b)
print("Undangan tidak hadir:", undangan - (webinar_a | webinar_b))
