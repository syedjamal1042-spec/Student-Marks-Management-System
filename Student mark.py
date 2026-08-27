students = {}

while True:

    print("\n1. Add Student")
    print("2. View Students")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # CREATE
    if choice == "1":

        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))

        if marks >= 80:
            grade = "A"

        elif marks >= 70:
            grade = "B"

        elif marks >= 60:
            grade = "C"

        elif marks >= 50:
            grade = "D"

        else:
            grade = "F"

        students[name] = {
            "marks": marks,
            "grade": grade
        }

        print("Student added successfully!")

    # READ
    elif choice == "2":

        if len(students) == 0:
            print("No students found")

        else:
            for name, data in students.items():
                print("Name:", name)
                print("Marks:", data["marks"])
                print("Grade:", data["grade"])
                print("----------------")

    # UPDATE
    elif choice == "3":

        name = input("Enter student name: ")

        if name in students:

            marks = float(input("Enter new marks: "))

            if marks >= 80:
                grade = "A"

            elif marks >= 70:
                grade = "B"

            elif marks >= 60:
                grade = "C"

            elif marks >= 50:
                grade = "D"

            else:
                grade = "F"

            students[name]["marks"] = marks
            students[name]["grade"] = grade

            print("Student updated!")

        else:
            print("Student not found")

    # DELETE
    elif choice == "4":

        name = input("Enter student name: ")

        if name in students:
            del students[name]
            print("Student deleted!")

        else:
            print("Student not found")

    # EXIT
    elif choice == "5":

        print("Program closed")
        break

    else:
        print("Invalid choice")