todo_list ={} #dictionary

while True:
    print('/n====pilih menu todp_list====')
    print('1. Tambah tugas')
    print('2. Tampilkan semua tugas')
    print('3. Tandai tugas selesai')
    print('4. Menghapus tugas')
    print('5. Jumlah tugas yang sudah selesai dan yang belum')
    print('6. Keluar')

    pilihan = input('Masukkan pilihan Anda (1-6): ') #masukan tugas

    if pilihan == '1':
        tugas = input('masukan nama tugas :')
        
        if tugas in todo_list:
            print('Tugas sudah ada dalam daftar.') 
        else:
            todo_list[tugas] = "belom selesai"
            print(f" tugas' {tugas}' berhasil ditambahkan ke daftar.") #menyimpan tugas

    elif pilihan == '2':  #menampilkan semua tugas
        if not todo_list:
            print(int('tugas masih kosong.'))
        else:
            print('\nDaftar tugas:')
        for tugas, status in todo_list.items():
            print(f'-tugas: {tugas} [{status}]')

    elif pilihan == '3': #masukan namatugas yang udah
        tugas = input('masukan nama tugas yang selesai:').lower()
        if tugas in todo_list:
            todo_list[tugas] = "selesai"
            print(f"tugas '{tugas}' telah ditandai sebagai selesai.")
        else:
            print("tugas ditemukan dalam daftar.")

    elif pilihan == '4':  #masukan tugas yang dihapus
        tugas = input('masukan nama tugas yang ingin dihapus:').lower()
        if tugas in todo_list:
            del todo_list[tugas]
            print(f"tugas '{tugas}' berhasil dihapus dari daftar.")
        else:
            print("tugas tidak ditemukan.")

    elif pilihan == '5':  #jumlah tugas yangg uda ama belom
        selesai = list(todo_list.values()).count("selesai")
        belum_selesai = list(todo_list.values()).count("belom selesai")
        print(f'tugas yang sudah selesai:{selesai}')
        print(f'tugas yang belum selesai:{belum_selesai}')

    elif pilihan == '6': #keluar dari sistem
        print('keluar')
        break

    else:
        print('pilihan ngak valid.')
        break


            
