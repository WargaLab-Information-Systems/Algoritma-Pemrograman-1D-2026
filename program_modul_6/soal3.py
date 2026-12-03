def evaluasi_kelayakan(data_pc):
    """Layak jika status 'Normal' dan RAM minimal 8 GB.
    Sengaja tidak memvalidasi tipe data RAM, sehingga akan
    error jika RAM berisi teks yang bukan angka."""
    nama, status, ram = data_pc
    ram_angka = int(ram)           
    if status.strip().lower() == "normal" and ram_angka >= 8:
        return "Layak"
    return "Tidak Layak"

jumlah = int(input("Masukkan jumlah PC yang akan didata: "))
inventaris = []   

for i in range(jumlah):
    print(f"\nData PC ke-{i + 1}")
    nama = input("Nama PC            : ")
    status = input("Status (Normal/Rusak): ")
    ram = input("Kapasitas RAM (GB)  : ")
    inventaris.append([nama, status, ram])

print("\n=== HASIL EVALUASI ===")
for pc in inventaris:
    try:
        hasil = evaluasi_kelayakan(pc)
    except (ValueError, TypeError):
        hasil = "Format RAM Kacau"

    print('{ "PC": "' + pc[0] + '", "Status": "' + hasil + '" }')