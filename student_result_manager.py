student = {}

while True:
    print("\n---STUDENT MANAGER APP---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Student Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        name = input("Enter student name: ")
        roll_number = input("Enter roll number: ")
        marks_input = input("Enter marks (comma separated): ")
        marks_list = [float(mark.strip()) for mark in marks_input.split(",") if mark.strip()]
        student[roll_number] = {"name": name, "marks": marks_list}
        print(f"{name} Successfully Added!")

    # View Students
    elif choice == "2":
        if not student:
            print("No student found!")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    # Check Student Result
    elif choice == "3":
        roll_number = input("Enter roll number: ")

        if roll_number in student:
            marks = student[roll_number]["marks"]
            average_marks = sum(marks) / len(marks) if marks else 0

            if average_marks >= 40:
                print("Pass")
            else:
                print("Fail")
        else:
            print("Student not found!")

    # Exit
    elif choice == "4":
        print("Exiting......")
        break
    else:
        print("Invalid Input! Please try again.")
