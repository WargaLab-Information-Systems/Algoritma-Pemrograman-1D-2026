# Soal 4 - Jendral Wito di markas CIA
pin = int(input("Masukkan PIN 3 digit: "))
jam = int(input("Jam kedatangan (0-23): "))

# Memisahkan digit
d1 = pin // 100
d2 = (pin // 10) % 10
d3 = pin % 10

# Menentukan status pintu
if pin % 5 == 0:
    if jam < 12:
        status = "Garasi Pagi Terbuka"
    else:
        status = "Garasi Malam Terbuka, Lampu Dinyalakan"
elif pin % 2 == 0:
    if d1 + d3 == d2:
        status = "Garasi VIP Terbuka Khusus Bos"
    else:
        status = "Kode Genap Ditolak, Alarm Berbunyi!"
else:
    status = "Akses Ditolak"

# Menentukan mode CCTV
if jam > 18:
    cctv = "Mode Malam Merekam"
else:
    cctv = "Mode Siang Standby"

print("=== SISTEM GARASI CIA ===")
print("Digit 1 / 2 / 3 :", d1, "/", d2, "/", d3)
print("Status pintu    :", status)
print("CCTV            :", cctv)