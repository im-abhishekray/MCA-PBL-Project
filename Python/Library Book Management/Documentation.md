# PROJECT REPORT: Library Book Management System

**Course:** Master of Computer Applications (MCA) — 1st Semester  
**Subject:** Problem Solving Using Python (MCA17400)  
**Technology Stack:** Python 3, SQLite3 (CLI Application)

---

## 1. Abstract
The **Library Book Management System** is a Python CLI application backed by SQLite that automates book inventory and circulation tracking. Librarians or users can add books, search by title or author, issue available copies to borrowers, and process returns while keeping real-time availability accurate.

## 2. Problem Statement
Develop a basic library system to add books, search for books, issue books, and return books while maintaining a simple record of available and issued books.

## 3. Objectives
- Maintain accurate book stock (`total_qty` and `available_qty`) in SQLite (`library_books.db`).
- Enable fast keyword search across book titles and authors.
- Prevent over-issuing when available copies reach zero.
- Track active borrowers and return dates cleanly.

## 4. System Requirements
- **Software:** Python 3.x, SQLite3 (standard library `sqlite3` and `datetime`).
- **Hardware:** Standard PC/Laptop with 2 GB RAM and 50 MB free disk space.

## 5. Database Design
| Table | Columns | Constraints |
|---|---|---|
| `books` | `book_id INTEGER`, `title TEXT`, `author TEXT`, `total_qty INTEGER`, `available_qty INTEGER` | `PRIMARY KEY (book_id)` |
| `issues` | `issue_id INTEGER`, `book_id INTEGER`, `borrower TEXT`, `issue_date TEXT`, `return_date TEXT` | `PRIMARY KEY (issue_id)`, `FOREIGN KEY (book_id) REFERENCES books(book_id) ON DELETE CASCADE` |

## 6. Algorithm / Working Steps
1. Initialize `books` and `issues` tables on startup and seed default books if empty.
2. Present CLI menu (`Add Book`, `View All Books`, `Search Book`, `Issue Book`, `Return Book`, `View Issued Books`, `Exit`).
3. On **Issue Book**, verify `available_qty > 0`, decrement `available_qty` by 1, and insert a row into `issues` with today's ISO date.
4. On **Return Book**, list active unreturned issues (`return_date IS NULL`), set `return_date` to today's date, and increment `available_qty` by 1.

## 7. Sample Output
```text
Library Book Management System
1. Add Book
2. View All Books
3. Search Book
4. Issue Book
5. Return Book
6. View Issued Books
0. Exit
Choice: 2

ID   Title                        Author               Available / Total
1    Python Crash Course          Eric Matthes         3/4
2    Database System Concepts     Silberschatz         3/3
3    Artificial Intelligence      Stuart Russell       2/2
4    Clean Code                   Robert C. Martin     2/3
```

## 8. Conclusion & Future Scope
The application reliably manages library book circulation and prevents inventory inconsistencies through relational foreign keys and transactions. Future upgrades can include due-date fine calculation and member registration.
