# Arithmetic operation with result analysis

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
op = input("Enter an arithmetic operator (+, -, *, /, %, //, **): ")

valid = True

if op == '+':
    result = num1 + num2
elif op == '-':
    result = num1 - num2
elif op == '*':
    result = num1 * num2
elif op == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error: Division by zero is not allowed.")
        valid = False
elif op == '%':
    if num2 != 0:
        result = num1 % num2
    else:
        print("Error: Modulo by zero is not allowed.")
        valid = False
elif op == '//':
    if num2 != 0:
        result = num1 // num2
    else:
        print("Error: Division by zero is not allowed.")
        valid = False
elif op == '**':
    result = num1 ** num2
else:
    print("Error: Invalid operator.")
    valid = False

if valid:
    print(f"\nResult of {num1} {op} {num2} = {result}")

    # Comparison operators: check sign of the result
    if result > 0:
        print("The result is positive.")
    elif result < 0:
        print("The result is negative.")
    else:
        print("The result is zero.")

    # Comparison + Boolean (logical) operators: check range 0 to 100
    if result >= 0 and result <= 100:
        print("The result is within the range 0 to 100.")
    else:
        print("The result is outside the range 0 to 100.")

    # Boolean operator 'not' used to show the same check differently
    out_of_range = not (0 <= result <= 100)
    print("Out of range (Boolean):", out_of_range)