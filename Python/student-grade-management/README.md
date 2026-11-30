# Student Grade Management System

A Python CLI application with SQLite storage to manage student records, dynamic subject marks, percentage, grade calculation, pass/fail status, and highest/lowest marks.

## Features
- Add students with any number of user-defined subjects and marks (0–100)
- View summary of all students (Total, Percentage, Grade, Pass/Fail)
- View detailed subject-wise report card by Roll No
- Find highest and lowest scoring students
- Delete student records (automatically removes linked marks)

## Database Schema (`student_grades.db`)
- **students**: `roll_no` (PK), `name`
- **marks**: `id` (PK), `roll_no` (FK), `subject`, `score`

## Grading Criteria
- Fail (`F`) if any subject score < 40
- `A+` (>= 90%), `A` (>= 80%), `B+` (>= 70%), `B` (>= 60%), `C` (>= 50%), `D` (>= 40%)

## Run
```bash
python main.py
```
