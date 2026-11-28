# Personal Expense Tracker

A simple Python CLI application with SQLite storage to record daily expenses, view transaction history, and calculate total and category-wise spending.

## Features
- Record expenses with custom category, amount, note, and date
- View all recorded expenses sorted by date
- Calculate overall total expenditure and category-wise spending summary
- Delete expense entries by ID

## Database Schema (`expense_tracker.db`)
- **expenses**: `id` (PK), `exp_date`, `category`, `amount`, `note`

## Run
```bash
python main.py
```
