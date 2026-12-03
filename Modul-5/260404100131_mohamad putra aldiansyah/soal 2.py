def piliandorm():
    kata= input("masukan kata: ")
    return kata
  
def cek_palindrom():
    kata = piliandorm()
    if kata ==kata[::-1]:
        return True
    else:
        return False

if cek_palindrom():
    print("kata tersebut adalah palindrom")
else:
    print("kata tersebut bukan palindrom")