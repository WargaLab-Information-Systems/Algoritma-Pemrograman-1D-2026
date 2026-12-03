pc = []   #list

jumlah = int(input("Masukkan jumlah PC: "))

for i in range(jumlah):
    print("\nData PC ke-", i + 1)

    nama = input("Masukkan nama PC: ")
    status = input("Masukkan status PC (normal/rusak): ")
    
  
    try:                                              #integer membuat jadi angka
        ram = int(input("Masukkan kapasitas RAM: "))
    except ValueError:                                 #eror klu input bkn angka
        ram = input_ram_mentah = "kacau" 

    pc.append([nama, status, ram])


def evaluasi(status, ram):
   
    if status.lower() == "normal" and ram >= 8: #lower biar jadi serasih
        return "layak"
    else:
        return "tidak Layak"


print("\nHasil Evaluasi:")

for data in pc:
    try:
        hasil = evaluasi(data[1], data[2])
    except TypeError:
        hasil = "Format RAM Kacau"

    print('{ "PC": "' + data[0] + '", "Status": "' + hasil + '" }')
