students = {}

# Accept the number of students
n = input("Enter number of students: ")
while not n.isdigit() or int(n) == 0:
    n = input("Please enter a valid number (greater than 0): ")
n = int(n)

# Accept names and marks
for i in range(n):
    name = input("\nEnter name of student " + str(i + 1) + ": ")
    marks = input("Enter marks of " + name + " (0-100): ")
    while not marks.isdigit() or int(marks) > 100:
        marks = input("Invalid marks. Enter marks between 0 and 100: ")
    students[name] = int(marks)

# Topper(s)
highest = max(students.values())
print("\n===== RESULTS =====")
print("Topper(s):")
for name in students:
    if students[name] == highest:
        print(" ", name, "-", highest)

# Average marks
total = sum(students.values())
average = total / len(students)
print("\nAverage marks:", round(average, 2))

# Students scoring above average
print("\nStudents scoring above average:")
found = False
for name in students:
    if students[name] > average:
        print(" ", name, "-", students[name])
        found = True
if not found:
    print("  None")

# Details in alphabetical order
print("\nStudent details (alphabetical order):")
print("Name\t\tMarks")
for name in sorted(students):
    print(name, "\t\t", students[name])