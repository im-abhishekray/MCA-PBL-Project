# PROJECT REPORT: Student Grade Management System

**Course:** Master of Computer Applications (MCA) — 1st Semester  
**Subject:** Problem Solving Using Python (MCA17400)  
**Technology Stack:** Python 3, SQLite3 (CLI Application)

---

## 1. Abstract
The **Student Grade Management System** is a menu-driven Python command-line application designed to store, calculate, and analyze student academic performance using an embedded SQLite relational database. Users can dynamically enter student details and marks for any number of subjects, generate report cards, and identify top and lowest performers.

## 2. Problem Statement
Develop a Python program to enter student details and marks in different subjects. The system calculates total marks, percentage, grade, and pass/fail status, and can display the highest and lowest marks.

## 3. Objectives
- Eliminate manual calculation errors for totals, percentages, and grades.
- Support dynamic subject entry per student without hardcoded subject limits.
- Maintain persistent student and subject marks records in SQLite (`student_grades.db`).
- Provide instant report cards and topper/lowest-scorer analytics.

## 4. System Requirements
- **Software:** Python 3.x, SQLite3 (built-in `sqlite3` module), Windows/Linux/macOS terminal.
- **Hardware:** Standard PC/Laptop with 2 GB RAM and 50 MB free disk space.

## 5. Database Design
| Table | Columns | Constraints |
|---|---|---|
| `students` | `roll_no TEXT`, `name TEXT` | `PRIMARY KEY (roll_no)` |
| `marks` | `id INTEGER`, `roll_no TEXT`, `subject TEXT`, `score REAL` | `PRIMARY KEY (id)`, `FOREIGN KEY (roll_no) REFERENCES students(roll_no) ON DELETE CASCADE` |

## 6. Algorithm / Working Steps
1. Initialize SQLite database (`setup_db()`) and seed default sample students if empty.
2. Display main menu (`1. Add Student`, `2. View All Students`, `3. View Report Card`, `4. Highest and Lowest Marks`, `5. Delete Student`, `0. Exit`).
3. On **Add Student**, accept Roll No, Name, number of subjects, and validated marks (0–100) for each subject, then save to `students` and `marks`.
4. `find_grade(scores)` computes total, percentage, pass/fail (`score >= 40` in every subject), and letter grade (`A+` to `F`).
5. Display formatted summary tables, individual report cards, or highest/lowest records as requested.

## 7. Sample Output
```text
Student Grade Management System
1. Add Student
2. View All Students
3. View Report Card
4. Highest and Lowest Marks
5. Delete Student
0. Exit
Choice: 2

Roll No    Name                 Total    Percent   Grade  Status
MCA01      Aarav Sharma         425.0    85.00   % A      PASS
MCA02      Priya Verma          359.0    71.80   % B+     PASS
MCA03      Rohan Das            220.0    44.00   % F      FAIL
```

## 8. Conclusion & Future Scope
The system accurately automates student grade evaluation and persistent storage using Python and SQLite. Future enhancements can include CSV/PDF report card export and a web or GUI frontend.
