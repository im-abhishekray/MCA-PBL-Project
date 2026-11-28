import os
import sqlite3
from datetime import date

# Database file stored in the same folder as main.py
folder = os.path.dirname(os.path.abspath(__file__))
db_file = os.path.join(folder, "library_books.db")


def connect_db():
    conn = sqlite3.connect(db_file)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def setup_db():
    # Create books and issues tables
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            total_qty INTEGER NOT NULL,
            available_qty INTEGER NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            borrower TEXT NOT NULL,
            issue_date TEXT NOT NULL,
            return_date TEXT,
            FOREIGN KEY (book_id) REFERENCES books(book_id) ON DELETE CASCADE
        )
    """)

    # Add default sample books on first run
    cur.execute("SELECT COUNT(*) FROM books")
    if cur.fetchone()[0] == 0:
        sample_books = [
            ("Python Crash Course", "Eric Matthes", 4, 3),
            ("Database System Concepts", "Silberschatz", 3, 3),
            ("Artificial Intelligence", "Stuart Russell", 2, 2),
            ("Clean Code", "Robert C. Martin", 3, 2),
        ]
        for title, author, total, avail in sample_books:
            cur.execute(
                "INSERT INTO books (title, author, total_qty, available_qty) VALUES (?, ?, ?, ?)",
                (title, author, total, avail),
            )

        today = date.today().isoformat()
        cur.execute("INSERT INTO issues (book_id, borrower, issue_date) VALUES (1, 'Aarav', ?)", (today,))
        cur.execute("INSERT INTO issues (book_id, borrower, issue_date) VALUES (4, 'Priya', ?)", (today,))

    conn.commit()
    conn.close()


def add_book():
    title = input("Book Title: ").strip()
    author = input("Author Name: ").strip()
    if title == "" or author == "":
        print("Title and Author required.")
        return

    try:
        qty = int(input("Total Copies: ").strip())
        if qty <= 0:
            print("Copies must be greater than 0.")
            return
    except ValueError:
        print("Invalid number.")
        return

    conn = connect_db()
    conn.execute(
        "INSERT INTO books (title, author, total_qty, available_qty) VALUES (?, ?, ?, ?)",
        (title, author, qty, qty),
    )
    conn.commit()
    conn.close()
    print("Book added.")


def show_books():
    conn = connect_db()
    rows = conn.execute("SELECT book_id, title, author, total_qty, available_qty FROM books ORDER BY book_id").fetchall()
    conn.close()

    if len(rows) == 0:
        print("No books found.")
        return

    print("\nID   Title                        Author               Available / Total")
    for bid, title, author, total, avail in rows:
        print(f"{bid:<4} {title[:27]:<28} {author[:19]:<20} {avail}/{total}")


def search_book():
    key = input("Search title or author: ").strip()
    conn = connect_db()
    rows = conn.execute(
        "SELECT book_id, title, author, total_qty, available_qty FROM books WHERE title LIKE ? OR author LIKE ?",
        (f"%{key}%", f"%{key}%"),
    ).fetchall()
    conn.close()

    if len(rows) == 0:
        print("No matching books found.")
        return

    print("\nID   Title                        Author               Available / Total")
    for bid, title, author, total, avail in rows:
        print(f"{bid:<4} {title[:27]:<28} {author[:19]:<20} {avail}/{total}")


def issue_book():
    try:
        book_id = int(input("Book ID to issue: ").strip())
    except ValueError:
        print("Invalid Book ID.")
        return

    borrower = input("Borrower Name: ").strip()
    if borrower == "":
        print("Borrower name required.")
        return

    conn = connect_db()
    row = conn.execute("SELECT title, available_qty FROM books WHERE book_id = ?", (book_id,)).fetchone()

    if row is None:
        print("Book not found.")
        conn.close()
        return

    title, avail = row
    if avail <= 0:
        print("Book is out of stock.")
        conn.close()
        return

    # Reduce available count and record the issue
    conn.execute("UPDATE books SET available_qty = available_qty - 1 WHERE book_id = ?", (book_id,))
    conn.execute(
        "INSERT INTO issues (book_id, borrower, issue_date) VALUES (?, ?, ?)",
        (book_id, borrower, date.today().isoformat()),
    )
    conn.commit()
    conn.close()
    print(f"Issued '{title}' to {borrower}.")


def show_issued():
    conn = connect_db()
    rows = conn.execute("""
        SELECT i.issue_id, b.title, i.borrower, i.issue_date
        FROM issues i
        JOIN books b ON i.book_id = b.book_id
        WHERE i.return_date IS NULL
        ORDER BY i.issue_id
    """).fetchall()
    conn.close()

    if len(rows) == 0:
        print("No books currently issued.")
        return

    print("\nIssueID  Title                        Borrower           Date")
    for iid, title, borrower, idate in rows:
        print(f"{iid:<8} {title[:27]:<28} {borrower[:17]:<18} {idate}")


def return_book():
    show_issued()
    try:
        issue_id = int(input("\nIssue ID to return: ").strip())
    except ValueError:
        print("Invalid Issue ID.")
        return

    conn = connect_db()
    row = conn.execute("SELECT book_id, return_date FROM issues WHERE issue_id = ?", (issue_id,)).fetchone()

    if row is None:
        print("Issue ID not found.")
        conn.close()
        return

    book_id, ret_date = row
    if ret_date is not None:
        print("Already returned.")
        conn.close()
        return

    # Mark returned and increase available copies
    conn.execute("UPDATE issues SET return_date = ? WHERE issue_id = ?", (date.today().isoformat(), issue_id))
    conn.execute("UPDATE books SET available_qty = available_qty + 1 WHERE book_id = ?", (book_id,))
    conn.commit()
    conn.close()
    print("Book returned.")


def main():
    setup_db()
    while True:
        print("\nLibrary Book Management System")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. View Issued Books")
        print("0. Exit")
        ch = input("Choice: ").strip()

        if ch == "1":
            add_book()
        elif ch == "2":
            show_books()
        elif ch == "3":
            search_book()
        elif ch == "4":
            issue_book()
        elif ch == "5":
            return_book()
        elif ch == "6":
            show_issued()
        elif ch == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
