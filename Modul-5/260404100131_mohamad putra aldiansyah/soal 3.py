
def menghitung_nilai_akhir(nama, nilai_tugas, nilai_uts, nilai_uas):
    nilai_akhir = (nilai_tugas * 0.3) + (nilai_uts * 0.3) + (nilai_uas * 0.4)

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    if grade == "D":
        status = "Tidak Lulus"
    else:
        status = "Lulus"

    print("  =" * 35)
    print("       HASIL PERHITUNGAN NILAI")
    print("=" * 35)
    print("Nama Mahasiswa :", nama)
    print("Nilai Tugas    :", nilai_tugas)
    print("Nilai UTS      :", nilai_uts)
    print("Nilai UAS      :", nilai_uas)
    print("Nilai Akhir    :", nilai_akhir)
    print("Grade          :", grade)
    print("Status         :", status)
    print("=" * 35)


nama = input("Masukkan nama mahasiswa: ")
tugas = float(input("Masukkan nilai tugas: "))
uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))

menghitung_nilai_akhir(nama, tugas, uts, uas)



