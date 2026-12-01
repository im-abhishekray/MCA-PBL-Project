# QUIZ GAME USING PYTHON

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
The **Quiz Game Using Python** is an interactive multiple-choice quiz engine backed by SQLite3 (`quiz_game.db`). Players answer 4-option MCQs with validated `A/B/C/D` input, instant answer feedback, automated percentage/pass evaluation (`>= 50% -> PASS`), Top-10 leaderboard tracking, and dynamic question bank CRUD.

**Keywords:** Quiz Game, MCQ Engine, Leaderboard, Python, SQLite3, Interactive CLI

---

## Chapter 1 & 2: Introduction & Objectives
- **Problem Statement:** Build an interactive MCQ quiz in Python that presents questions, validates `A/B/C/D` answers, computes scores and percentages, and stores results persistently.
- **Objectives:** Seed starter Python/SQL MCQs (`setup_db()`), provide live answer feedback, persist timestamped attempts in `scores`, and support adding/deleting questions.

---

## Chapter 3 & 4: Planning & Requirements
| ID | Functional Requirement |
|---|---|
| FR1 | Play interactive quiz displaying each question and options `A–D`. |
| FR2 | Validate answer input strictly against `A/B/C/D` and show immediate feedback. |
| FR3 | Compute score, percentage, and `PASS` (`>= 50%`) / `TRY AGAIN` result. |
| FR4 | Log attempt into `scores` and display Top-10 leaderboard (`ORDER BY score DESC`). |
| FR5 | Add new custom 4-option MCQs and delete questions by ID. |

---

## Chapter 5: System Flow
```mermaid
flowchart TD
    A[Start Quiz Session] --> B[Fetch Questions from quiz_game.db]
    B --> C[Display Prompt & Options A-D]
    C --> D[Validate Input in A,B,C,D]
    D --> E{ans == correct_opt?}
    E -- Yes --> F[Print Correct, score += 1]
    E -- No --> G[Print Wrong, show correct]
    F --> H[Compute % & Save to scores]
    G --> H
```

---

## Chapter 6: Proposed Design
- `questions(id INTEGER PRIMARY KEY AUTOINCREMENT, prompt TEXT, opt_a TEXT, opt_b TEXT, opt_c TEXT, opt_d TEXT, correct_opt TEXT)`
- `scores(id INTEGER PRIMARY KEY AUTOINCREMENT, player_name TEXT, score INTEGER, total INTEGER, played_at TEXT)`

---

## Chapter 7: Experimental Result
### 7.1 Verified Execution Output
```text
Quiz Game
1. Play Quiz   2. View Scores   3. Add Question   4. Delete Question   0. Exit
Choice: 1 | Your Name: Abhishek Ray
Starting quiz for Abhishek Ray (5 questions)
...
Final Result: Abhishek Ray scored 5/5 (100.0%) - PASS

Choice: 2
Player               Score    Date
Abhishek Ray         5/5      2026-12-01 15:18
```

### 7.2 Executed Test Cases
| Test ID | Scenario | Observed Result | Status |
|---|---|---|---|
| TC01 | Play quiz with 5/5 right answers (`1`) | Outputs `5/5 (100.0%) - PASS` & logs score | PASS |
| TC02 | View leaderboard (`2`) | Displays `Abhishek Ray 5/5` | PASS |
| TC03 | Add custom MCQ (`3`) | Inserts ID 6 & prints `Question added.` | PASS |
| TC04 | Delete Question ID 6 (`4`) | Removes ID 6 & prints `Question deleted.` | PASS |

---

## Chapter 8 & 9: Future Scope & Conclusion
- **Future Scope:** Randomized question shuffling, per-question timers, category tags, and GUI interface.
- **Conclusion:** Demonstrates interactive control loops, input validation, and SQLite3 persistence cleanly. Full formatted report: [Quiz_Game_BWU_Project_Report.pdf](Quiz_Game_BWU_Project_Report.pdf).
