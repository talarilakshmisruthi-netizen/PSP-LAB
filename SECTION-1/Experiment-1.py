#basic calculator

num1 = float(input("Enter number: "))
num2 = float(input("Enter number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

ch = int(input("Enter choice: "))

if ch == 1:
    print("Addition =", num1+ num2)
elif ch == 2:
    print("Subtraction =", num1 - num2)
elif ch == 3:
    print("Multiplication =", num1 * num2)
elif ch == 4:
    if num2 != 0:
        print("Division =", num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid choice")
    