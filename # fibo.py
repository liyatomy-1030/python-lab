# fibo.py
def fibonacci(n):
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

# main.py
import fibo
n = int(input("Enter number of terms: "))
print(fibo.fibonacci(n))
