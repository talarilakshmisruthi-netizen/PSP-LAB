#sum of n numbers

n = int(input("Enter how many numbers: "))

total = 0

for i in range(n):
    num = int(input("Enter a number: "))
    total = total + num

print("Sum of", n, "numbers is:", total)