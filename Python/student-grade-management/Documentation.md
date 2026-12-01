# STUDENT GRADE MANAGEMENT SYSTEM

**A PROJECT REPORT**  
Submitted by **ABHISHEK RAY**  
- **Student Code:** `BWU/MCA/26/116`  
- **Registration Number:** `26102000497`  
- **Roll Number:** `26102410104`  
- **Degree:** Master of Computer Applications (MCA) — 1st Semester  
- **Department:** Department of Computer Science  
- **Institution:** Brainware University, Barasat, West Bengal  
- **Course:** Problem Solving Using Python (`MCA17400`)  
- **Date:** December 2026  

---

## Abstract
The **Student Grade Management System** is a Python-based command-line application designed to maintain student profiles, record subject-wise marks dynamically, and generate academic report cards backed by persistent SQLite3 storage (`student_grades.db`). It computes total marks, percentage, letter grade (`A+` through `F`), and subject-wise pass/fail status, as well as identifying highest and lowest performers.

**Keywords:** Student Management, Grade Calculation, Python, SQLite3, Academic Records, CLI

---

## Table of Contents
1. Chapter 1: Introduction
2. Chapter 2: Objective
3. Chapter 3: Planning
4. Chapter 4: Requirement Analysis
5. Chapter 5: System Flow
6. Chapter 6: Proposed Design
7. Chapter 7: Experimental Result
8. Chapter 8: Future Scope
9. Chapter 9: Conclusion
10. Appendices & References

---

## Chapter 1: Introduction
### 1.1 General
Educational institutions manage substantial volumes of student records and subject-wise examination scores. Manually computing totals, percentages, pass/fail checks, and class toppers across spreadsheets or paper registers introduces repetitive effort and arithmetic risk. This application automates those operations through a structured terminal menu backed by `student_grades.db`.

### 1.2 Background & Problem Statement
Developed under Problem Solving Using Python (`MCA17400`), the program accepts student details and marks across any number of subjects, evaluates totals, percentages, letter grades, and pass/fail status (`score >= 40` in every subject), persists records in SQLite3 with cascade deletes, and reports cohort extremes.

### 1.3 Scope
- Add new student profiles with dynamic subject count and validated marks (`0–100`).
- View tabular cohort summaries with total, percentage, grade, and `PASS`/`FAIL`.
- Generate individual subject-wise report cards for any Roll No.
- Identify highest and lowest scoring students dynamically.
- Delete student records with automatic foreign-key cascade cleanup.

---

## Chapter 2: Objective
- **Primary Objective:** Build a reliable, menu-driven Python and SQLite3 application automating student record storage, dynamic mark entry, grade computation, and cohort analytics.
- **Expected Outcome:** A zero-dependency CLI application (`main.py`) backed by `student_grades.db` supporting end-to-end grade evaluation.

---

## Chapter 3: Planning
| Phase | Main Activity | Deliverable |
|---|---|---|
| 1 | Requirement Analysis | Functional & Non-Functional Specification |
| 2 | System & Database Design | DFD, ERD, and Flow Diagrams |
| 3 | Implementation | `main.py` & `student_grades.db` |
| 4 | Verification & Testing | Executed Test Case Observations |
| 5 | Documentation | `Student_Grade_Management_BWU_Project_Report.pdf` & `Documentation.md` |

---

## Chapter 4: Requirement Analysis
### 4.1 Functional Requirements
| ID | Requirement |
|---|---|
| FR1 | Add student with Roll No, Name, dynamic subject count, and validated marks (`0–100`). |
| FR2 | Display all stored students with total, percentage, grade, and `PASS`/`FAIL` status. |
| FR3 | Generate a detailed subject-wise report card for any Roll No. |
| FR4 | Identify and display highest and lowest scoring students. |
| FR5 | Delete student record with cascade removal of linked subject marks. |
| FR6 | Seed default sample records (`MCA01–MCA03`) automatically on first launch. |

### 4.2 Hardware & Software Requirements
- **Hardware:** Standard PC/Laptop (2 GB RAM, 50 MB disk space)
- **Software:** Python 3.x, SQLite3 (`sqlite3`, `os` standard library modules)

---

## Chapter 5: System Flow
### 5.1 Entity Relationship Diagram
```mermaid
erDiagram
    students ||--o{ marks : "1:N CASCADE"
    students {
        TEXT roll_no PK
        TEXT name
    }
    marks {
        INTEGER id PK
        TEXT roll_no FK
        TEXT subject
        REAL score
    }
```

### 5.2 Grade Evaluation Flowchart
```mermaid
flowchart TD
    A[Start] --> B[Fetch Subject Scores for Roll No]
    B --> C{All Scores >= 40?}
    C -- No --> D[Grade = F, Status = FAIL]
    C -- Yes --> E[Map Percentage to A+..D, Status = PASS]
    D --> F[Display Report Card]
    E --> F
```

---

## Chapter 6: Proposed Design
### 6.1 Database Tables
- `students(roll_no TEXT PRIMARY KEY, name TEXT NOT NULL)`
- `marks(id INTEGER PRIMARY KEY AUTOINCREMENT, roll_no TEXT NOT NULL, subject TEXT NOT NULL, score REAL NOT NULL, FOREIGN KEY (roll_no) REFERENCES students(roll_no) ON DELETE CASCADE)`

### 6.2 Grade Calculation Logic (`find_grade`)
- Any subject `< 40` -> Grade `F`, Status `FAIL`
- Passed all & `>= 90%` -> `A+` | `80–89.99%` -> `A` | `70–79.99%` -> `B+` | `60–69.99%` -> `B` | `50–59.99%` -> `C` | `< 50%` -> `D`

---

## Chapter 7: Experimental Result
### 7.1 Verified Execution Output
```text
Student Grade Management System
1. Add Student  2. View All Students  3. View Report Card  4. Highest and Lowest Marks  5. Delete Student  0. Exit
Choice: 2
Roll No    Name                 Total    Percent   Grade  Status
MCA01      Aarav Sharma         346.0    86.50   % A      PASS
MCA02      Priya Verma          295.0    73.75   % B+     PASS
MCA03      Rohan Das            179.0    44.75   % F      FAIL

Choice: 4
Highest: Aarav Sharma (MCA01) - 346.0 (86.50%)
Lowest : Rohan Das (MCA03) - 179.0 (44.75%)
```

### 7.2 Executed Test Cases
| Test ID | Scenario | Observed Result | Status |
|---|---|---|---|
| TC01 | View seeded cohort (`2`) | Displays `MCA01–MCA03` with totals, `%`, grade & status | PASS |
| TC02 | Add student `MCA04` (`1`) | Saved into `students` & `marks` tables | PASS |
| TC03 | View report card `MCA04` (`3`) | `Total: 275.0`, `91.67%`, Grade `A+`, `PASS` | PASS |
| TC04 | Check subject `< 40` (`MCA03`) | `DBMS=34` triggers Grade `F` & `FAIL` | PASS |
| TC05 | Delete `MCA04` (`5`) | Student and linked marks cascade deleted | PASS |

---

## Chapter 8 & 9: Future Scope & Conclusion
- **Future Scope:** In-place mark editing, PDF/CSV report export, Tkinter/web dashboard, and role-based login.
- **Conclusion:** Successfully automates academic grade evaluation and persistent SQLite3 storage cleanly with zero external dependencies. Also see [Student_Grade_Management_BWU_Project_Report.pdf](Student_Grade_Management_BWU_Project_Report.pdf).
