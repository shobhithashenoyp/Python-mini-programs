my_list = []
count = 0          # keeps track of the number of elements (instead of len())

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
        my_list = my_list + [item]
        count = count + 1
        print(item, "appended to the list.")

    elif choice == '2':
        item = input("Enter element to insert: ")
        pos = input("Enter position (index) to insert at: ")

        # check that pos contains only digits
        valid = True
        if pos == "":
            valid = False
        for ch in pos:
            if ch not in "0123456789":
                valid = False

        if valid:
            # convert the string to a number manually
            pos_num = 0
            for ch in pos:
                d = 0
                for x in "0123456789":
                    if x == ch:
                        digit = d
                    d = d + 1
                pos_num = pos_num * 10 + digit

            # build a new list with the item placed at pos_num
            new_list = []
            i = 0
            inserted = False
            for x in my_list:
                if i == pos_num:
                    new_list = new_list + [item]
                    inserted = True
                new_list = new_list + [x]
                i = i + 1
            if not inserted:            # position is at or beyond the end
                new_list = new_list + [item]
            my_list = new_list
            count = count + 1
            print(item, "inserted into the list.")
        else:
            print("Please enter a valid whole number for position.")

    elif choice == '3':
        item = input("Enter element to remove: ")
        new_list = []
        removed = False
        for x in my_list:
            if x == item and not removed:   # skip only the first match
                removed = True
            else:
                new_list = new_list + [x]
        if removed:
            my_list = new_list
            count = count - 1
            print(item, "removed from the list.")
        else:
            print(item, "not found in the list.")

    elif choice == '4':
        item = input("Enter element to search: ")
        found = False
        i = 0
        for x in my_list:
            if x == item and not found:
                found = True
                position = i
            i = i + 1
        if found:
            print(item, "found at index", position)
        else:
            print(item, "not found in the list.")

    elif choice == '5':
        if count == 0:
            print("The list is empty, nothing to sort.")
        else:
            # bubble sort
            i = 0
            while i < count - 1:
                j = 0
                while j < count - 1 - i:
                    if my_list[j] > my_list[j + 1]:
                        temp = my_list[j]
                        my_list[j] = my_list[j + 1]
                        my_list[j + 1] = temp
                    j = j + 1
                i = i + 1
            print("List sorted:", my_list)

    elif choice == '6':
        if count == 0:
            print("The list is empty.")
        else:
            print("Current list:", my_list)

    elif choice == '7':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")