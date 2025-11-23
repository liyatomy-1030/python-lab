a, b, c = map(int, input("Enter three numbers: ").split())
largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c
print("Largest:", largest)
