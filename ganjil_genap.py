x = int(input("angka : "))

if x == 0:
    print("0 Bukan bilangan ganjil maupun genap")
else:
    if x % 2 == 0:
        print("genap")
    else:
        print("ganjil")