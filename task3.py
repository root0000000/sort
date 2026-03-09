def factorial(n):
    for i in range(1, n):
        n *= i
    return n

n = int(input())

print("Silnia=", factorial(n))