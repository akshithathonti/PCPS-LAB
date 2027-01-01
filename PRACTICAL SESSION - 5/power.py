def power(a, n):
    if n == 0:
        return 1
    else:
        return a * power(a, n - 1)


base = int(input("Enter the base: "))
exp = int(input("Enter the power: "))

if exp < 0:
    print("Enter a non-negative power")
else:
    print("Result =", power(base, exp))