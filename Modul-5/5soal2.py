def is_palindrom(kata):
    return kata == kata[::-1]


kata = input("Masukkan sebuah kata: ").lower().strip()

hasil = is_palindrom(kata)

print("Hasil fungsi:", hasil)
if hasil:
    print("Kata '" + kata + "' merupakan palindrom")
else:
    print("Kata '" + kata + "' bukan palindrom")