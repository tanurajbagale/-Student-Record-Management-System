# Student Academic Management System – OOP

A beginner-friendly, menu-driven Python project for managing student details, marks, attendance and academic reports using Object-Oriented Programming.

## Features
- Add, view, search, update and delete student records
- Enter marks for subjects, calculate average and assign grades
- Record attendance and calculate attendance percentage
- Save data in CSV files so records remain after closing the program
- Validate marks and handle missing records and invalid input

## OOP concepts used
- **Classes and objects:** `Student`, `Subject`, `Examination`, `AcademicSystem`
- **Encapsulation:** private-style attributes and properties in `Student`
- **Inheritance:** `Student` inherits from `Person`
- **Abstraction:** `Person` is an abstract base class
- **Polymorphism:** `Student` provides its own implementation of `get_details()`

## Requirements
- Python 3.8 or later
- No external packages required

## Run
1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

```bash
python main.py
```

CSV data files are created automatically in the `data` folder when records are saved.

## Project structure
```text
Student-Academic-Management-System-OOP/
├── main.py
├── models.py
├── academic_system.py
├── README.md
├── requirements.txt
├── .gitignore
└── data/
    └── .gitkeep
```

## Grade criteria
A+ (90–100), A (80–89), B (70–79), C (60–69), D (40–59), F (below 40). The grade is based on the average of entered subject marks.

## Author
Student submission – update this section with your name, PRN, class and division before submission.
