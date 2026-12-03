def cek_palindrom(kata):
    if kata == kata[::-1]:
        return True
    else:
        return False

user_input = input("Masukkan sebuah kata untuk diperiksa: ")
hasil_palindrom = cek_palindrom(user_input)

print(f"Apakah kata '{user_input}' adalah palindrom? {hasil_palindrom}")