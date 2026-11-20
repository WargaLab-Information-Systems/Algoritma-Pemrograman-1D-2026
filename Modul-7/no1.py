list = {}

while True:
    print("PILIH MENU YANG KAMU BUTUHKAN SESUAI URUTAN ANGKA")
    print("1. menambahkan tugas")
    print("2. tampilkan semua tugas")
    print("3. menandai tugas yang selesai ")
    print("4. menghapus tugas")
    print("5. menampilkan jumlah tugas yang sudah selesai dan yang belum")
    print("6. SELESAI")

    try:
        menu = int(input("pilih menu: "))
    except ValueError:
        print("input harus berupa angka! ")
        continue 

    if menu == 1 :
        tugas = input("tambahkan tugas :")
        list[tugas]="belum selesai"
        print(list)

    elif menu == 2 :
        print(list)

    elif menu == 3:
        tugas = input("masukkan tugas yg sudah selesai :")
        if tugas in list:
            list[tugas] = "selesai"
            print("tugas selesai!!")
            print(list)
        else:
            print("tugas tidak ada")

    elif menu == 4:
        tugas = input("masukkan tugas yang ingin dihapus :")
        if tugas in list:
            del list[tugas]
            print("tugas berhasil di hapus")
            print(list)
        else:
            print("tugas tidak ada")

    elif menu == 5:
        selesai = 0
        belum_selesai = 0
        for status in list.values():
            if status == selesai:
                selesai += 1
            else:
                belum_selesai+= 1
        print("jumlah tugas selesai", selesai)
        print("jumlah tugas yang belum selesai", belum_selesai)

    elif menu == 6:
        print(list)
        break

    else:
        print("MENU YANG ANDA INPUTKAN TIDAK ADA")
