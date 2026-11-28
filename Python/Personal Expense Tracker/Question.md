# Project 4: Personal Expense Tracker

## Problem Statement
Create a simple application where users can record daily expenses such as food, travel, shopping, and education. The program calculates total expenditure and category-wise spending.

## Features (SQLite + CLI)
- Persistent SQLite storage (`expense_tracker.db`) with `expenses` table.
- Record daily expenses with Date, Category (`Food`, `Travel`, `Shopping`, `Education`, `Other`), Amount, and Note.
- View all expenses in a formatted table.
- Calculate overall total expenditure and category-wise spending breakdown (`GROUP BY category`).
- Delete an expense entry by ID.
