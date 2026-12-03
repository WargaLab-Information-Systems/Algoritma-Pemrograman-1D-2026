
tugas = {}

def tambah_tugas():
    try:
        nama = input("Masukkan nama tugas: ")

        if nama == "":
            print("Nama tugas tidak boleh kosong!")
        elif nama in tugas:
            print("Tugas sudah ada!")
        else:
            tugas[nama] = "Belum Selesai"
            print("Tugas berhasil ditambahkan!")

    except Exception:
        print("Terjadi kesalahan saat menambahkan tugas!")


def tampilkan_tugas():
    try:
        if len(tugas) == 0:
            print("Belum ada tugas.")
        else:
            print("\n=== DAFTAR TUGAS ===")
            for nama, status in tugas.items():
                print(nama, ":", status)

    except Exception:
        print("Terjadi kesalahan saat menampilkan tugas!")


def selesaikan_tugas():
    try:
        nama = input("Masukkan nama tugas yang selesai: ")

        if nama == "":
            print("Nama tugas tidak boleh kosong!")
        elif nama in tugas:
            tugas[nama] = "Selesai"
            print("Tugas berhasil ditandai selesai!")
        else:
            print("Tugas tidak ditemukan!")

    except Exception:
        print("Terjadi kesalahan saat mengubah status tugas!")


def hapus_tugas():
    try:
        nama = input("Masukkan nama tugas yang ingin dihapus: ")

        if nama == "":
            print("Nama tugas tidak boleh kosong!")
        elif nama in tugas:
            del tugas[nama]
            print("Tugas berhasil dihapus!")
        else:
            print("Tugas tidak ditemukan!")

    except Exception:
        print("Terjadi kesalahan saat menghapus tugas!")


def hitung_tugas():
    try:
        selesai = 0
        belum = 0

        for status in tugas.values():
            if status == "Selesai":
                selesai += 1
            else:
                belum += 1

        print("Jumlah tugas selesai:", selesai)
        print("Jumlah tugas belum selesai:", belum)

    except Exception:
        print("Terjadi kesalahan saat menghitung tugas!")


while True:
    try:
        print("\n===== MENU TO-DO LIST =====")
        print("1. Tambah Tugas")
        print("2. Tampilkan Semua Tugas")
        print("3. Tandai Tugas Selesai")
        print("4. Hapus Tugas")
        print("5. Hitung Jumlah Tugas")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_tugas()
        elif pilihan == "2":
            tampilkan_tugas()
        elif pilihan == "3":
            selesaikan_tugas()
        elif pilihan == "4":
            hapus_tugas()
        elif pilihan == "5":
            hitung_tugas()
        elif pilihan == "0":
            print("Terima kasih telah menggunakan To-Do List!")
            break
        else:
            print("Pilihan tidak valid!")

    except Exception:
        print("Terjadi kesalahan, silakan coba lagi!")
