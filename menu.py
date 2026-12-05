# Menu-driven program

while True:
    print("\n----- MENU -----")
    print("1. Check whether a number is even or odd")
    print("2. Find the largest of three numbers")
    print("3. Generate the multiplication table of a number")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        n = int(input("Enter a number: "))
        if n % 2 == 0:
            print(f"{n} is even.")
        else:
            print(f"{n} is odd.")

    elif choice == '2':
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        c = float(input("Enter third number: "))

        if a >= b and a >= c:
            largest = a
        elif b >= a and b >= c:
            largest = b
        else:
            largest = c
        print(f"The largest number is {largest}")

    elif choice == '3':
        n = int(input("Enter a number: "))
        limit = int(input("Enter the limit (e.g., 10): "))
        print(f"\nMultiplication table of {n}:")
        for i in range(1, limit + 1):
            print(f"{n} x {i} = {n * i}")

    elif choice == '4':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 4.")