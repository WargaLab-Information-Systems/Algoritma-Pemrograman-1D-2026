list_awal = []
while True:
    nama = input("Masukkan nama asisten awal (ketik 'cukup' untuk berhenti): ")
    if nama.lower() == "cukup":
        break
    list_awal.append(nama)

asisten_awal = tuple(list_awal)  

asisten_tambahan = input("Masukkan nama asisten tambahan yang baru bergabung: ")
asisten_akhir = asisten_awal + (asisten_tambahan,)

list_hari = []
while True:
    hari = input("Masukkan nama hari tugas (ketik 'cukup' untuk berhenti): ")
    if hari.lower() == "cukup":
        break
    list_hari.append(hari)

hari_tugas = tuple(list_hari)
asisten_libur = input("Masukkan nama asisten yang dikecualikan: ")
hari_libur = input("Masukkan hari pengecualiannya: ")

print("=== JADWAL SHIFT ===")
for asisten in asisten_akhir:
    for hari in hari_tugas:
        if asisten == asisten_libur and hari == hari_libur:
            continue   
        print(f"Shift: {asisten} - {hari}")