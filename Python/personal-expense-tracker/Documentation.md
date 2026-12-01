# PERSONAL EXPENSE TRACKER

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
The **Personal Expense Tracker** is a Python CLI application backed by SQLite3 (`expense_tracker.db`) that records daily expenses (category, amount, note, ISO date) and computes total expenditure alongside category-wise spending summaries via SQL `SUM()` and `GROUP BY`.

**Keywords:** Expense Tracker, Budgeting, Category Aggregation, Python, SQLite3, SQL GROUP BY

---

## Chapter 1 & 2: Introduction & Objectives
- **Problem Statement:** Create an application where users record daily expenses such as Food, Travel, Shopping, and Education, compute total expenditure, and analyze category-wise spending.
- **Objectives:** Normalize categories (`.title()`), validate positive amounts (`> 0`), auto-default blank dates to today, and compute grouped SQL summaries.

---

## Chapter 3 & 4: Planning & Requirements
| ID | Functional Requirement |
|---|---|
| FR1 | Add expense with Category, positive Amount (`Rs.`), Note, and `YYYY-MM-DD` date. |
| FR2 | View all expenses ordered newest-first (`exp_date DESC, id DESC`). |
| FR3 | Compute Total Expenditure and Category-wise Summary (`SUM`, `COUNT`, `GROUP BY`). |
| FR4 | Delete any expense record by numeric Expense ID. |

---

## Chapter 5: System Flow
```mermaid
flowchart TD
    A[Start] --> B[Query SUM amount FROM expenses]
    B --> C[Query GROUP BY category ORDER BY SUM DESC]
    C --> D[Format Total & Category Table]
    D --> E[Display Summary]
```

---

## Chapter 6: Proposed Design
- `expenses(id INTEGER PRIMARY KEY AUTOINCREMENT, exp_date TEXT NOT NULL, category TEXT NOT NULL, amount REAL NOT NULL, note TEXT)`

---

## Chapter 7: Experimental Result
### 7.1 Verified Execution Output
```text
Personal Expense Tracker
Choice: 3
Total Expenditure: Rs. 1509.00

Category         Items  Spent (Rs.)
Education        1      650.00
Shopping         1      499.00
Food             1      240.00
Travel           1      120.00

Choice: 1 -> Category: Books | Amount: 350 | Note: Algorithm Guide -> Expense saved.
Choice: 3 -> Total Expenditure: Rs. 1859.00
```

### 7.2 Executed Test Cases
| Test ID | Scenario | Observed Result | Status |
|---|---|---|---|
| TC01 | View 4 seeded expenses (`2`) | Displays IDs 1–4 ordered newest-first | PASS |
| TC02 | View initial SQL summary (`3`) | `Rs. 1509.00` across 4 categories | PASS |
| TC03 | Add `Books` `Rs. 350.00` (`1`) | Saved & updated total to `Rs. 1859.00` | PASS |
| TC04 | Delete Expense ID 5 (`4`) | Prints `Expense deleted.` | PASS |

---

## Chapter 8 & 9: Future Scope & Conclusion
- **Future Scope:** Monthly budget alerts, date-range filters, CSV/PDF export, and Matplotlib spending charts.
- **Conclusion:** Delivers accurate daily expense logging and SQL category analytics in pure Python + SQLite3. Full formatted report: [Personal_Expense_Tracker_BWU_Project_Report.pdf](Personal_Expense_Tracker_BWU_Project_Report.pdf).
