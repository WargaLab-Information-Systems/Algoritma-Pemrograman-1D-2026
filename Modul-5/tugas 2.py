kata = input("Masukkan sebuah kata: ")

def palindrom(kata):
    kata = kata.lower()

    if kata == kata[::-1]:
        return True
    else:
        return False

if palindrom(kata):
    print("Kata", kata, "adalah palindrom.")
else:
    print("Kata", kata, "bukan palindrom.")