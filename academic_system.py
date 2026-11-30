import csv
from pathlib import Path
from models import Student

DATA_DIR = Path(__file__).parent / "data"
STUDENTS_FILE = DATA_DIR / "students.csv"
MARKS_FILE = DATA_DIR / "marks.csv"
ATTENDANCE_FILE = DATA_DIR / "attendance.csv"

class Subject:
    def __init__(self, name):
        self.name = name

class Examination:
    def __init__(self, subject, marks):
        self.subject = Subject(subject)
        self.marks = float(marks)

class AcademicSystem:
    def __init__(self):
        DATA_DIR.mkdir(exist_ok=True)
        self.students = {}
        self._load_data()

    def _load_data(self):
        if STUDENTS_FILE.exists():
            with STUDENTS_FILE.open(newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    self.students[row["roll_number"]] = Student(
                        row["roll_number"], row["name"], row["department"])
        if MARKS_FILE.exists():
            with MARKS_FILE.open(newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    student = self.students.get(row["roll_number"])
                    if student:
                        student.add_marks(row["subject"], float(row["marks"]))
        if ATTENDANCE_FILE.exists():
            with ATTENDANCE_FILE.open(newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    student = self.students.get(row["roll_number"])
                    if student:
                        student.add_attendance(row["date"], row["status"])

    def _save_students(self):
        with STUDENTS_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["roll_number", "name", "department"])
            writer.writeheader()
            for student in self.students.values():
                writer.writerow({"roll_number": student.roll_number,
                                 "name": student.name, "department": student.department})

    def _save_marks(self):
        with MARKS_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["roll_number", "subject", "marks"])
            writer.writeheader()
            for student in self.students.values():
                for subject, marks in student.marks.items():
                    writer.writerow({"roll_number": student.roll_number,
                                     "subject": subject, "marks": marks})

    def _save_attendance(self):
        with ATTENDANCE_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["roll_number", "date", "status"])
            writer.writeheader()
            for student in self.students.values():
                for item in student.attendance:
                    writer.writerow({"roll_number": student.roll_number,
                                     "date": item["date"], "status": item["status"]})

    def add_student(self, roll, name, department):
        roll = str(roll).strip()
        if not roll or roll in self.students:
            raise ValueError("Roll number is empty or already exists.")
        if not name.strip() or not department.strip():
            raise ValueError("Name and department are required.")
        self.students[roll] = Student(roll, name.strip(), department.strip())
        self._save_students()

    def search_student(self, roll):
        return self.students.get(str(roll))

    def update_student(self, roll, name, department):
        student = self.search_student(roll)
        if not student:
            raise KeyError("Student record not found.")
        student.set_name(name)
        student.department = department
        self._save_students()

    def delete_student(self, roll):
        roll = str(roll)
        if roll not in self.students:
            raise KeyError("Student record not found.")
        del self.students[roll]
        self._save_students()
        self._save_marks()
        self._save_attendance()

    def add_marks(self, roll, subject, marks):
        student = self.search_student(roll)
        if not student:
            raise KeyError("Student record not found.")
        if not subject.strip():
            raise ValueError("Subject cannot be empty.")
        examination = Examination(subject.strip(), marks)
        student.add_marks(examination.subject.name, examination.marks)
        self._save_marks()

    def record_attendance(self, roll, date, status):
        student = self.search_student(roll)
        if not student:
            raise KeyError("Student record not found.")
        if not date.strip():
            raise ValueError("Date cannot be empty.")
        student.add_attendance(date.strip(), status)
        self._save_attendance()

    def display_all(self):
        if not self.students:
            print("No student records available.")
            return
        for student in self.students.values():
            print(student)

    def display_report(self, roll):
        student = self.search_student(roll)
        if not student:
            raise KeyError("Student record not found.")
        print("\n----- ACADEMIC REPORT -----")
        print(student.get_details())
        print("Marks:")
        if student.marks:
            for subject, marks in student.marks.items():
                print(f"  {subject}: {marks:g}/100")
        else:
            print("  No marks entered.")
        print(f"Average: {student.calculate_average():.2f}")
        print(f"Grade: {student.calculate_grade()}")
        print("Attendance:")
        if student.attendance:
            for item in student.attendance:
                print(f"  {item['date']}: {item['status']}")
            present = sum(x["status"] == "Present" for x in student.attendance)
            percentage = present / len(student.attendance) * 100
            print(f"Attendance percentage: {percentage:.2f}%")
        else:
            print("  No attendance recorded.")
