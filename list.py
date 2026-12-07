my_list = []

while True:
    print("\n===== LIST OPERATIONS MENU =====")
    print("1. Append an element")
    print("2. Insert an element")
    print("3. Remove an element")
    print("4. Search for an element")
    print("5. Sort the list")
    print("6. Display the list")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == '1':
        item = input("Enter element to append: ")
        my_list.append(item)
        print(item, "appended to the list.")

    elif choice == '2':
        item = input("Enter element to insert: ")
        pos = input("Enter position (index) to insert at: ")
        if pos.isdigit():
            my_list.insert(int(pos), item)
            print(item, "inserted at position", pos)
        else:
            print("Please enter a valid whole number for position.")

    elif choice == '3':
        item = input("Enter element to remove: ")
        if item in my_list:
            my_list.remove(item)
            print(item, "removed from the list.")
        else:
            print(item, "not found in the list.")

    elif choice == '4':
        item = input("Enter element to search: ")
        if item in my_list:
            print(item, "found at index", my_list.index(item))
        else:
            print(item, "not found in the list.")

    elif choice == '5':
        if len(my_list) == 0:
            print("The list is empty, nothing to sort.")
        else:
            my_list.sort()
            print("List sorted:", my_list)

    elif choice == '6':
        if len(my_list) == 0:
            print("The list is empty.")
        else:
            print("Current list:", my_list)

    elif choice == '7':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")