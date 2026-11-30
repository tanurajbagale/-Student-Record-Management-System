from academic_system import AcademicSystem

def read_int(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                raise ValueError(f"Value must be at least {minimum}.")
            if maximum is not None and value > maximum:
                raise ValueError(f"Value must not exceed {maximum}.")
            return value
        except ValueError as error:
            print(f"Invalid input: {error}")

def main():
    system = AcademicSystem()
    while True:
        print("\n===== STUDENT ACADEMIC MANAGEMENT SYSTEM =====")
        print("1. Add student\n2. View all students\n3. Search student")
        print("4. Update student\n5. Delete student\n6. Enter/update marks")
        print("7. Record attendance\n8. Display academic report\n9. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                roll = input("Roll number: ").strip()
                name = input("Student name: ").strip()
                dept = input("Department: ").strip()
                system.add_student(roll, name, dept)
                print("Student added successfully.")
            elif choice == "2":
                system.display_all()
            elif choice == "3":
                student = system.search_student(input("Enter roll number: ").strip())
                print(student if student else "Student not found.")
            elif choice == "4":
                roll = input("Roll number to update: ").strip()
                name = input("New name: ").strip()
                dept = input("New department: ").strip()
                system.update_student(roll, name, dept)
                print("Student updated.")
            elif choice == "5":
                system.delete_student(input("Roll number to delete: ").strip())
                print("Student deleted.")
            elif choice == "6":
                roll = input("Roll number: ").strip()
                subject = input("Subject: ").strip()
                marks = float(input("Marks (0-100): "))
                system.add_marks(roll, subject, marks)
                print("Marks saved.")
            elif choice == "7":
                roll = input("Roll number: ").strip()
                date = input("Date (YYYY-MM-DD): ").strip()
                status = input("Present or Absent: ").strip().title()
                system.record_attendance(roll, date, status)
                print("Attendance saved.")
            elif choice == "8":
                system.display_report(input("Enter roll number: ").strip())
            elif choice == "9":
                print("Thank you for using the system.")
                break
            else:
                print("Please enter a choice from 1 to 9.")
        except (ValueError, KeyError, FileNotFoundError) as error:
            print(f"Error: {error}")

if __name__ == "__main__":
    main()
