def nilai(status, ram):
    if not ram.isdigit():
        return "Format RAM Kacau"
    return "Layak" if status .lower() == "normal" and int(ram) >= 8 else "Tidak Layak"

data = [[input("Nama PC: "), input("Status (normal/rusak): "), input("RAM (GB): ")]
        for _ in range(int(input("Jumlah PC: ")))]

for nama, status, ram in data:
    print('{ "PC": "' + nama + '", "Status": "' + nilai(status, ram) + '" }')