def hitung_nilai_mahasiswa(nama, tugas, uts, uas):
    nilai_akhir = (0.30 * tugas) + (0.30 * uts) + (0.40 * uas)
    
   
    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"
        
    
    if grade in ["A", "B", "C"]:
        status = "Lulus"
    else:
        status = "Tidak Lulus"
        
    
    print("====Hasil Penilaian Mahasiswa ====")
    print(f"Nama Mahasiswa : {nama}")
    print(f"Nilai Tugas    : {tugas}")
    print(f"Nilai UTS      : {uts}")
    print(f"Nilai UAS      : {uas}")
    print(f"Nilai Akhir    : {nilai_akhir:.2f}")
    print(f"Grade          : {grade}")
    print(f"Status         : {status}")

nama_mhs = input("Masukkan nama mahasiswa: ")
nilai_tugas = float(input("Masukkan nilai tugas: "))
nilai_uts = float(input("Masukkan nilai UTS: "))
nilai_uas = float(input("Masukkan nilai UAS: "))

hitung_nilai_mahasiswa(nama_mhs, nilai_tugas, nilai_uts, nilai_uas)