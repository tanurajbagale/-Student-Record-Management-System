from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @abstractmethod
    def get_details(self):
        pass

class Student(Person):
    def __init__(self, roll_number, name, department):
        super().__init__(name)
        self._roll_number = str(roll_number)
        self._department = department
        self._marks = {}
        self._attendance = []

    @property
    def roll_number(self):
        return self._roll_number

    @property
    def department(self):
        return self._department

    @department.setter
    def department(self, value):
        if not value.strip():
            raise ValueError("Department cannot be empty.")
        self._department = value.strip()

    @property
    def marks(self):
        return self._marks.copy()

    @property
    def attendance(self):
        return self._attendance.copy()

    def set_name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    def add_marks(self, subject, marks):
        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")
        self._marks[subject] = float(marks)

    def add_attendance(self, date, status):
        if status not in ("Present", "Absent"):
            raise ValueError("Status must be Present or Absent.")
        self._attendance.append({"date": date, "status": status})

    def calculate_average(self):
        return sum(self._marks.values()) / len(self._marks) if self._marks else 0.0

    def calculate_grade(self):
        average = self.calculate_average()
        if not self._marks:
            return "N/A"
        if average >= 90: return "A+"
        if average >= 80: return "A"
        if average >= 70: return "B"
        if average >= 60: return "C"
        if average >= 40: return "D"
        return "F"

    def get_details(self):
        return f"Roll: {self.roll_number} | Name: {self.name} | Department: {self.department}"

    def __str__(self):
        return self.get_details()
