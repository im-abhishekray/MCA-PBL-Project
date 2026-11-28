# Project 1: Student Grade Management System

## Problem Statement
Develop a Python program to enter student details and marks in different subjects. The system calculates total marks, percentage, grade, and pass/fail status. It can also display the highest and lowest marks.

## Features (SQLite + CLI)
- Persistent SQLite storage (`student_grades.db`) with `students` and `marks` tables.
- Add student details and subject-wise marks (with validation 0–100).
- Automatic calculation of Total Marks, Percentage, Grade (`A+` to `F`), and Pass/Fail status.
- View all student summaries, detailed report card by Roll No, and Highest/Lowest scorers.
- Delete a student record cleanly (cascading marks deletion).
