#menu driven calcuator

while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 5:
        break

    if ch >= 1 and ch <= 4:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        if ch == 1:
            print("Result =", a + b)
        elif ch == 2:
            print("Result =", a - b)
        elif ch == 3:
            print("Result =", a * b)
        elif ch == 4:
            if b != 0:
                print("Result =", a / b)
            else:
                print("Cannot divide by zero")
    else:
        print("Invalid choice")