n = int(input("Masukkan panjang deret Fibonacci: "))

a, b = 0, 1
count = 0

print(f"Deret Fibonacci dengan {n} bilangan:")

while count < n:
    print(a, end=" ")
    a, b = b, a + b
    count += 1

print()