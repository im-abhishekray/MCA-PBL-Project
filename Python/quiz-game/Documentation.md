# PROJECT REPORT: Quiz Game Using Python

**Course:** Master of Computer Applications (MCA) — 1st Semester  
**Subject:** Problem Solving Using Python (MCA17400)  
**Technology Stack:** Python 3, SQLite3 (CLI Application)

---

## 1. Abstract
The **Quiz Game Using Python** is an interactive command-line multiple-choice quiz application backed by SQLite. It presents questions sequentially, validates user answers, provides immediate feedback, calculates total score and percentage, and maintains a persistent leaderboard.

## 2. Problem Statement
Create an interactive quiz containing multiple-choice questions. The program displays questions, accepts answers, calculates the score, and displays the final result.

## 3. Objectives
- Store MCQ questions and player score history in SQLite (`quiz_game.db`).
- Validate user inputs strictly to accept only `A`, `B`, `C`, or `D`.
- Allow users to expand or manage the question bank dynamically (Add/Delete questions).
- Display final score, percentage, and Pass/Try Again result.

## 4. System Requirements
- **Software:** Python 3.x, SQLite3 (`sqlite3` and `datetime` modules).
- **Hardware:** Standard PC/Laptop with 2 GB RAM and 50 MB free disk space.

## 5. Database Design
| Table | Columns | Constraints |
|---|---|---|
| `questions` | `id INTEGER`, `prompt TEXT`, `opt_a TEXT`, `opt_b TEXT`, `opt_c TEXT`, `opt_d TEXT`, `correct_opt TEXT` | `PRIMARY KEY (id)` |
| `scores` | `id INTEGER`, `player_name TEXT`, `score INTEGER`, `total INTEGER`, `played_at TEXT` | `PRIMARY KEY (id)` |

## 6. Algorithm / Working Steps
1. Initialize `questions` and `scores` tables and seed default MCQs if empty.
2. Present CLI menu (`Play Quiz`, `View Scores`, `Add Question`, `Delete Question`, `Exit`).
3. On **Play Quiz**, accept player name, iterate through all questions in `questions`, validate `A/B/C/D`, increment score on correct answers, and save final score with timestamp in `scores`.
4. **View Scores** queries top 10 attempts ordered by highest score.

## 7. Sample Output
```text
Q1. Which keyword defines a function in Python?
  A. func
  B. def
  C. function
  D. define
Answer (A/B/C/D): B
Correct

Final Result: Tester scored 5/5 (100.0%) - PASS
```

## 8. Conclusion & Future Scope
The Quiz Game demonstrates database-driven interactive CLI programming with dynamic question management. Future enhancements can include timed quizzes, category filtering, and randomized question ordering.
