import os
import sqlite3
from datetime import date

# Database file stored in the same folder as main.py
folder = os.path.dirname(os.path.abspath(__file__))
db_file = os.path.join(folder, "expense_tracker.db")


def connect_db():
    return sqlite3.connect(db_file)


def setup_db():
    # Create expenses table
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            exp_date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            note TEXT
        )
    """)

    # Add default sample expenses on first run
    if conn.execute("SELECT COUNT(*) FROM expenses").fetchone()[0] == 0:
        today = date.today().isoformat()
        samples = [
            (today, "Food", 240.0, "Lunch and Coffee"),
            (today, "Travel", 120.0, "Metro and Auto"),
            (today, "Education", 650.0, "Python Book"),
            (today, "Shopping", 499.0, "USB Drive"),
        ]
        for row in samples:
            conn.execute("INSERT INTO expenses (exp_date, category, amount, note) VALUES (?, ?, ?, ?)", row)

    conn.commit()
    conn.close()


def add_expense():
    category = input("Category (e.g. Food, Travel, Shopping, Education): ").strip().title()
    if category == "":
        print("Category required.")
        return

    try:
        amount = float(input("Amount (Rs.): ").strip())
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
    except ValueError:
        print("Invalid amount.")
        return

    note = input("Note: ").strip()
    exp_date = input(f"Date (YYYY-MM-DD, enter for {date.today().isoformat()}): ").strip()
    if exp_date == "":
        exp_date = date.today().isoformat()

    conn = connect_db()
    conn.execute(
        "INSERT INTO expenses (exp_date, category, amount, note) VALUES (?, ?, ?, ?)",
        (exp_date, category, amount, note),
    )
    conn.commit()
    conn.close()
    print("Expense saved.")


def show_expenses():
    conn = connect_db()
    rows = conn.execute("SELECT id, exp_date, category, amount, note FROM expenses ORDER BY exp_date DESC, id DESC").fetchall()
    conn.close()

    if len(rows) == 0:
        print("No expenses found.")
        return

    print("\nID   Date         Category       Amount     Note")
    for eid, dt, cat, amt, note in rows:
        print(f"{eid:<4} {dt:<12} {cat[:13]:<14} {amt:<10.2f} {note}")


def expense_summary():
    # Calculate total spending and category-wise totals using SQL
    conn = connect_db()
    row = conn.execute("SELECT SUM(amount) FROM expenses").fetchone()
    total = row[0] if row[0] is not None else 0.0

    rows = conn.execute(
        "SELECT category, COUNT(*), SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC"
    ).fetchall()
    conn.close()

    print(f"\nTotal Expenditure: Rs. {total:.2f}")
    if len(rows) > 0:
        print("\nCategory         Items  Spent (Rs.)")
        for cat, cnt, amt in rows:
            print(f"{cat[:15]:<16} {cnt:<6} {amt:.2f}")


def remove_expense():
    try:
        eid = int(input("Expense ID to delete: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    conn = connect_db()
    cur = conn.execute("DELETE FROM expenses WHERE id = ?", (eid,))
    conn.commit()
    conn.close()

    if cur.rowcount > 0:
        print("Expense deleted.")
    else:
        print("ID not found.")


def main():
    setup_db()
    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Total and Category Summary")
        print("4. Delete Expense")
        print("0. Exit")
        ch = input("Choice: ").strip()

        if ch == "1":
            add_expense()
        elif ch == "2":
            show_expenses()
        elif ch == "3":
            expense_summary()
        elif ch == "4":
            remove_expense()
        elif ch == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
