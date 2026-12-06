while True:
    print("\n===== STRING OPERATIONS MENU =====")
    print("1. String Concatenation")
    print("2. String Replication")
    print("3. Convert Case (Upper <-> Lower)")
    print("4. Count Occurrence of Character/Substring")
    print("5. Replace a Word in the String")
    print("6. Split and Join Strings")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == '1':
        s1 = input("Enter first string: ")
        s2 = input("Enter second string: ")
        print("Concatenated string:", s1 + s2)

    elif choice == '2':
        s = input("Enter a string: ")
        n = input("Enter number of times to replicate: ")
        if n.isdigit():
            print("Replicated string:", s * int(n))
        else:
            print("Please enter a valid whole number.")

    elif choice == '3':
        s = input("Enter a string: ")
        print("Uppercase    :", s.upper())
        print("Lowercase    :", s.lower())
        print("Swapped case :", s.swapcase())

    elif choice == '4':
        s = input("Enter the main string: ")
        sub = input("Enter character/substring to count: ")
        print(f"'{sub}' occurs {s.count(sub)} time(s) in the string.")

    elif choice == '5':
        s = input("Enter the main string: ")
        old = input("Enter the word to be replaced: ")
        new = input("Enter the new word: ")
        if old in s:
            print("Updated string:", s.replace(old, new))
        else:
            print(old, "not found in the string.")

    elif choice == '6':
        s = input("Enter a string (words separated by spaces): ")
        words = s.split()
        print("After split :", words)
        sep = input("Enter a separator to join with (e.g. -, _): ")
        print("After join  :", sep.join(words))

    elif choice == '7':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")