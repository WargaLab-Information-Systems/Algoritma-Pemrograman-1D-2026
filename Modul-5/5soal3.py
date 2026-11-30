def hitung_nilai_akhir(nama, tugas, uts, uas):
    nilai_akhir = 0.3 * tugas + 0.3 * uts + 0.4 * uas

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    status = "Tidak Lulus" if grade == "D" else "Lulus"

    print("Nama        :", nama)
    print("Nilai Akhir :", round(nilai_akhir, 2))
    print("Grade       :", grade)
    print("Status      :", status)


nama = input("Nama mahasiswa: ")
tugas = float(input("Nilai tugas: "))
uts = float(input("Nilai UTS: "))
uas = float(input("Nilai UAS: "))

hitung_nilai_akhir(nama, tugas, uts, uas)