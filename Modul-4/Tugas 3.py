n = int(input("Masukkan bilangan bulat positif n: "))

for i in range(1, n +1):

    for j in range(1, i + 1):
        print(j, end="")

    for s in range((n - i) * 2):
        print(" ", end="")

    for k in range(i, 0, -1):
        print(k, end="")

    print()