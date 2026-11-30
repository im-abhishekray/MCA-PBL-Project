# PROJECT REPORT: Personal Expense Tracker

**Course:** Master of Computer Applications (MCA) — 1st Semester  
**Subject:** Problem Solving Using Python (MCA17400)  
**Technology Stack:** Python 3, SQLite3 (CLI Application)

---

## 1. Abstract
The **Personal Expense Tracker** is a lightweight Python CLI application using SQLite to help users log daily expenses under any category (such as Food, Travel, Shopping, Education, etc.) and analyze both total expenditure and category-wise spending.

## 2. Problem Statement
Create a simple application where users can record daily expenses such as food, travel, shopping, and education. The program calculates total expenditure and category-wise spending.

## 3. Objectives
- Provide persistent daily expense recording in SQLite (`expense_tracker.db`).
- Allow flexible, user-defined expense categories without hardcoded restrictions.
- Aggregate total spending and category-wise breakdown using SQL `SUM()` and `GROUP BY`.
- Support viewing and deleting individual expense records.

## 4. System Requirements
- **Software:** Python 3.x, SQLite3 (`sqlite3` and `datetime` modules).
- **Hardware:** Standard PC/Laptop with 2 GB RAM and 50 MB free disk space.

## 5. Database Design
| Table | Columns | Constraints |
|---|---|---|
| `expenses` | `id INTEGER`, `exp_date TEXT`, `category TEXT`, `amount REAL`, `note TEXT` | `PRIMARY KEY (id)` |

## 6. Algorithm / Working Steps
1. Initialize `expenses` table and seed sample expenses if empty.
2. Display CLI menu (`Add Expense`, `View All Expenses`, `Total and Category Summary`, `Delete Expense`, `Exit`).
3. On **Add Expense**, accept category, positive amount, optional note, and date (defaults to today), then insert into `expenses`.
4. On **Summary**, run `SELECT SUM(amount)` and `SELECT category, COUNT(*), SUM(amount) ... GROUP BY category` to display spending insights.

## 7. Sample Output
```text
Total Expenditure: Rs. 1509.00

Category         Items  Spent (Rs.)
Education        1      650.00
Shopping         1      499.00
Food             1      240.00
Travel           1      120.00
```

## 8. Conclusion & Future Scope
The tracker simplifies personal budgeting with SQLite aggregation and clean CLI reporting. Future improvements can include monthly budget limits and CSV export.
