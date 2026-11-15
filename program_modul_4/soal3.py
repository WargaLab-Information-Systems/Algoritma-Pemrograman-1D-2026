n = int(input("Masukkan bilangan bulat positif (n): "))
for i in range(1, n + 1):
    
    left_side = ""
    for j in range(1, i + 1):
        left_side += str(j) + " "
    spasi = " " * (2 * (n - i))

    for k in range( i, 0, -1):
        print(" ", end=" ") 

    for i in range(1, n + 1):
        right_side += str(i) + " "
    print(left_side + spasi + right_side)