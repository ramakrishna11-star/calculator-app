def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def main():
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    print("Addition       :", add(num1, num2))
    print("Subtraction    :", subtract(num1, num2))
    print("Multiplication :", multiply(num1, num2))
    try:
        print("Division       :", divide(num1, num2))
    except ValueError as e:
        print("Division       :", e)


if __name__ == "__main__":
    main()
