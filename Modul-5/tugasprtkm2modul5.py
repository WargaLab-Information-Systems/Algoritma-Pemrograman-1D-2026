
# Program Menentukan Kata Palindrom
def palindrom(kata):
    if kata == kata[::-1]:
        return True
    else:
        return False
# Input kata dari pengguna
kata = input("Masukkan sebuah kata: ")

# Memanggil fungsi
hasil = palindrom(kata)

# Menampilkan hasil
if hasil == True:
    print(f"Kata '{kata}' adalah Palindrom.")
else:
    print(f"Kata '{kata}' bukan Palindrom.")
