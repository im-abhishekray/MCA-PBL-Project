# LIBRARY BOOK MANAGEMENT SYSTEM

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
The **Library Book Management System** is a menu-driven Python CLI application developed to automate book inventory tracking, keyword catalog searches, and issue/return workflows using SQLite3 (`library_books.db`). Every issue decrements `available_qty` only when stock `> 0`, and every return stamps `return_date` while restoring stock atomically.

**Keywords:** Library Management, Book Issue, Return Tracking, Python, SQLite3, Inventory Control

---

## Chapter 1 & 2: Introduction & Objectives
- **Problem Statement:** Develop a library system in Python to add books, search by title/author, issue books to borrowers, and record returns while accurately maintaining available vs. issued copies.
- **Objectives:** Separate catalog storage (`books`) from circulation history (`issues`), prevent over-issuing or duplicate returns, and support fast keyword lookup via SQL `LIKE`.

---

## Chapter 3 & 4: Planning & Requirements
| ID | Functional Requirement |
|---|---|
| FR1 | Add books with Title, Author, and positive integer Total Copies. |
| FR2 | List all books ordered by `book_id` showing `Available / Total`. |
| FR3 | Search books by title or author substring (`LIKE`). |
| FR4 | Issue available copies (`available_qty > 0`) and record borrower & `issue_date`. |
| FR5 | Return active issues (`return_date IS NULL`) and restore `available_qty`. |
| FR6 | Display all currently unreturned issued books. |

---

## Chapter 5: System Flow
```mermaid
erDiagram
    books ||--o{ issues : "1:N CASCADE"
    books {
        INTEGER book_id PK
        TEXT title
        TEXT author
        INTEGER total_qty
        INTEGER available_qty
    }
    issues {
        INTEGER issue_id PK
        INTEGER book_id FK
        TEXT borrower
        TEXT issue_date
        TEXT return_date
    }
```

---

## Chapter 6: Proposed Design
- **Catalog (`books`):** Tracks static `total_qty` and live `available_qty`.
- **Circulation (`issues`):** Tracks active (`return_date IS NULL`) and completed (`return_date` populated) borrowings via `FOREIGN KEY (book_id) REFERENCES books(book_id) ON DELETE CASCADE`.

---

## Chapter 7: Experimental Result
### 7.1 Verified Execution Output
```text
Library Book Management System
Choice: 2
ID   Title                        Author               Available / Total
1    Python Crash Course          Eric Matthes         3/4
2    Database System Concepts     Silberschatz         3/3
3    Artificial Intelligence      Stuart Russell       2/2
4    Clean Code                   Robert C. Martin     2/3

Choice: 4 -> Book ID to issue: 2 | Borrower Name: Rohan
Issued 'Database System Concepts' to Rohan.

Choice: 5 -> Issue ID to return: 3
Book returned.
```

### 7.2 Executed Test Cases
| Test ID | Scenario | Observed Result | Status |
|---|---|---|---|
| TC01 | View catalog (`2`) | Shows 4 seeded books with `Available / Total` | PASS |
| TC02 | Search `'Python'` (`3`) | Matches Book ID 1 (`Python Crash Course`) | PASS |
| TC03 | Issue Book ID 2 (`4`) | Decrements stock & creates `IssueID 3` | PASS |
| TC04 | View issued list (`6`) | Displays `IssueID 3` assigned to `Rohan` | PASS |
| TC05 | Return `IssueID 3` (`5`) | Stamps `return_date` & restores stock (`3/3`) | PASS |

---

## Chapter 8 & 9: Future Scope & Conclusion
- **Future Scope:** Due-date tracking, overdue fine calculation, member directory, and GUI/web dashboard.
- **Conclusion:** Accurately automates library stock synchronization using Python 3 and SQLite3. Full formatted report: [Library_Book_Management_BWU_Project_Report.pdf](Library_Book_Management_BWU_Project_Report.pdf).
