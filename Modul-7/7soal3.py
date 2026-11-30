undangan = set(input("Undangan : ").replace(" ", "").split(","))
a = set(input("Peserta Webinar A: ").replace(" ", "").split(","))
b = set(input("Peserta Webinar B: ").replace(" ", "").split(","))

print("Semua peserta   :", a | b)
print("Hadir di keduanya:", a & b)
print("Hanya salah satu:", a ^ b)
print("Tidak hadir     :", undangan - (a | b))