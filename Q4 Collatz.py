def collatz (n):
    if n <= 0:
        return None
    if n == 1:
        return [1]
    if n % 2 == 0:
        return [n] + collatz(n //2)
    else:
        return [n] + collatz(3*n +1)

print(collatz(9))
print(collatz(21))
print(collatz(24))
print(collatz(100))
