

def fibonacci_upto_n(n):
    a, b = 0, 1
    series = []
    while a <= n:
        series.append(a)
        a, b = b, a + b
    return series

n = int(input("Enter a number: "))

print("Fibonacci series up to", n, "is:")
print(fibonacci_upto_n(n))
