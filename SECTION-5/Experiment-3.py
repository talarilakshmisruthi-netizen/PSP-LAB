def power(a, b):
    if b == 0:
        return 1
    else:
        return a * power(a, b-1)

a = int(input("Enter base: "))
b = int(input("Enter exponent: "))

print("Power =", power(a, b))