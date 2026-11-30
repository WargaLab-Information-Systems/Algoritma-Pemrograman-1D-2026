def ambil(p):
    d = []
    while (x := input(p)) != "cukup":
        d.append(x)
    return tuple(d)  

asisten = ambil("Asisten: ")
akhir = asisten + (input("Asisten tambahan: "),)  
hari = ambil("Hari: ")
ex = (input("Asisten pengecualian: "), input("Hari pengecualian: "))

for a in akhir:
    for b in hari:
        if (a, b) != ex:
            print(a, "-", b)