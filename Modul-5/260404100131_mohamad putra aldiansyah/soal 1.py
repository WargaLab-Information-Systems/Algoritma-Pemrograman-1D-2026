def pelangan(n):
    if n == 1 or n == 2:
        return 1
    else:
        return pelangan(n - 1) + pelangan(n - 2)

n = int(input("masukan hari ke-:"))

if n > 0 :
    print("jumlah pelangan pada hari ke-", n, "adalah", pelangan(n),"orang")
else:
    print("n harus bilangan positif!")