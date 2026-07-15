# Student Management System

students = {}

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Find Topper")
    print("7. Find Average Marks")
    print("8. Count Students")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    # 1. Add Student
    if choice == 1:
        roll = input("Enter Roll Number: ")
        if roll in students:
            print("Student already exists!")
        else:
            name = input("Enter Student Name: ")
            marks = float(input("Enter Marks: "))
            students[roll] = {"Name": name, "Marks": marks}
            print("Student added successfully!")

    # 2. Display Students
    elif choice == 2:
        if len(students) == 0:
            print("No student records found.")
        else:
            print("\nStudent Details:")
            for roll, details in students.items():
                print(f"Roll No: {roll}, Name: {details['Name']}, Marks: {details['Marks']}")

    # 3. Search Student
    elif choice == 3:
        roll = input("Enter Roll Number to Search: ")
        if roll in students:
            print("Student Found!")
            print("Name :", students[roll]["Name"])
            print("Marks:", students[roll]["Marks"])
        else:
            print("Student not found.")

    # 4. Update Marks
    elif choice == 4:
        roll = input("Enter Roll Number: ")
        if roll in students:
            new_marks = float(input("Enter New Marks: "))
            students[roll]["Marks"] = new_marks
            print("Marks updated successfully!")
        else:
            print("Student not found.")

    # 5. Delete Student
    elif choice == 5:
        roll = input("Enter Roll Number: ")
        if roll in students:
            del students[roll]
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    # 6. Find Topper
    elif choice == 6:
        if len(students) == 0:
            print("No student records found.")
        else:
            topper = max(students.items(), key=lambda x: x[1]["Marks"])
            print("\nTopper Details:")
            print("Roll No:", topper[0])
            print("Name:", topper[1]["Name"])
            print("Marks:", topper[1]["Marks"])

    # 7. Find Average Marks
    elif choice == 7:
        if len(students) == 0:
            print("No student records found.")
        else:
            total = sum(student["Marks"] for student in students.values())
            average = total / len(students)
            print("Average Marks =", average)

    # 8. Count Students
    elif choice == 8:
        print("Total Students =", len(students))

    # 9. Exit
    elif choice == 9:
        print("Thank you! Exiting Student Management System.")
        break

    else:
        print("Invalid Choice! Please enter a number between 1 and 9.")
