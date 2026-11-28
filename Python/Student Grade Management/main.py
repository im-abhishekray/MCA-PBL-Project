import os
import sqlite3

# Database file stored in the same folder as main.py
folder = os.path.dirname(os.path.abspath(__file__))
db_file = os.path.join(folder, "student_grades.db")


def connect_db():
    conn = sqlite3.connect(db_file)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def setup_db():
    # Create tables if they do not exist
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no TEXT PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS marks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT NOT NULL,
            subject TEXT NOT NULL,
            score REAL NOT NULL,
            FOREIGN KEY (roll_no) REFERENCES students(roll_no) ON DELETE CASCADE
        )
    """)

    # Add default sample students only on first run
    cur.execute("SELECT COUNT(*) FROM students")
    count = cur.fetchone()[0]
    if count == 0:
        sample_students = [
            ("MCA01", "Aarav Sharma", [("Python", 88), ("DBMS", 82), ("AI", 91), ("IWD", 85)]),
            ("MCA02", "Priya Verma", [("Python", 72), ("DBMS", 68), ("AI", 75), ("IWD", 80)]),
            ("MCA03", "Rohan Das", [("Python", 45), ("DBMS", 34), ("AI", 52), ("IWD", 48)]),
        ]
        for roll, name, sub_list in sample_students:
            cur.execute("INSERT INTO students (roll_no, name) VALUES (?, ?)", (roll, name))
            for sub, sc in sub_list:
                cur.execute("INSERT INTO marks (roll_no, subject, score) VALUES (?, ?, ?)", (roll, sub, sc))

    conn.commit()
    conn.close()


def find_grade(scores):
    if len(scores) == 0:
        return 0, 0, "N/A", "N/A"

    total = sum(scores)
    percent = total / len(scores)

    # Student must score at least 40 in every subject to pass
    passed = True
    for s in scores:
        if s < 40:
            passed = False
            break

    if not passed:
        grade = "F"
    elif percent >= 90:
        grade = "A+"
    elif percent >= 80:
        grade = "A"
    elif percent >= 70:
        grade = "B+"
    elif percent >= 60:
        grade = "B"
    elif percent >= 50:
        grade = "C"
    else:
        grade = "D"

    status = "PASS" if passed else "FAIL"
    return total, percent, grade, status


def add_student():
    roll = input("Roll No: ").strip().upper()
    name = input("Name: ").strip()
    if roll == "" or name == "":
        print("Roll No and Name required.")
        return

    try:
        n = int(input("Number of subjects: ").strip())
        if n <= 0:
            print("Enter at least 1 subject.")
            return
    except ValueError:
        print("Invalid number.")
        return

    # Collect subject names and marks from the user
    subject_list = []
    for i in range(1, n + 1):
        sub = input(f"Subject {i} name: ").strip()
        if sub == "":
            print("Subject name cannot be empty.")
            return

        while True:
            try:
                sc = float(input(f"Marks for {sub}: ").strip())
                if 0 <= sc <= 100:
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter a valid number.")

        subject_list.append((sub, sc))

    # Save student and marks to SQLite
    conn = connect_db()
    try:
        conn.execute("INSERT INTO students (roll_no, name) VALUES (?, ?)", (roll, name))
        for sub, sc in subject_list:
            conn.execute("INSERT INTO marks (roll_no, subject, score) VALUES (?, ?, ?)", (roll, sub, sc))
        conn.commit()
        print("Student saved.")
    except sqlite3.IntegrityError:
        print("Roll No already exists.")
    conn.close()


def show_students():
    conn = connect_db()
    students = conn.execute("SELECT roll_no, name FROM students ORDER BY roll_no").fetchall()

    if len(students) == 0:
        print("No students found.")
        conn.close()
        return

    print("\nRoll No    Name                 Total    Percent   Grade  Status")
    for roll, name in students:
        rows = conn.execute("SELECT score FROM marks WHERE roll_no = ?", (roll,)).fetchall()
        scores = []
        for r in rows:
            scores.append(r[0])

        total, percent, grade, status = find_grade(scores)
        print(f"{roll:<10} {name:<20} {total:<8.1f} {percent:<8.2f}% {grade:<6} {status}")

    conn.close()


def student_report():
    roll = input("Enter Roll No: ").strip().upper()
    conn = connect_db()
    st = conn.execute("SELECT name FROM students WHERE roll_no = ?", (roll,)).fetchone()

    if st is None:
        print("Student not found.")
        conn.close()
        return

    rows = conn.execute("SELECT subject, score FROM marks WHERE roll_no = ?", (roll,)).fetchall()
    conn.close()

    scores = []
    for r in rows:
        scores.append(r[1])

    total, percent, grade, status = find_grade(scores)
    print(f"\nReport Card for {st[0]} ({roll})")
    for sub, sc in rows:
        res = "PASS" if sc >= 40 else "FAIL"
        print(f"  {sub:<15} {sc:<6.1f} {res}")
    print(f"Total: {total:.1f}  Percentage: {percent:.2f}%  Grade: {grade}  Status: {status}")


def high_low():
    conn = connect_db()
    students = conn.execute("SELECT roll_no, name FROM students").fetchall()

    if len(students) == 0:
        print("No records available.")
        conn.close()
        return

    results = []
    for roll, name in students:
        rows = conn.execute("SELECT score FROM marks WHERE roll_no = ?", (roll,)).fetchall()
        scores = []
        for r in rows:
            scores.append(r[0])
        total, percent, _, _ = find_grade(scores)
        results.append((percent, total, roll, name))

    conn.close()

    top = max(results)
    low = min(results)
    print(f"\nHighest: {top[3]} ({top[2]}) - {top[1]:.1f} ({top[0]:.2f}%)")
    print(f"Lowest : {low[3]} ({low[2]}) - {low[1]:.1f} ({low[0]:.2f}%)")


def remove_student():
    roll = input("Enter Roll No to delete: ").strip().upper()
    conn = connect_db()
    cur = conn.execute("DELETE FROM students WHERE roll_no = ?", (roll,))
    conn.commit()
    conn.close()

    if cur.rowcount > 0:
        print("Student deleted.")
    else:
        print("Roll No not found.")


def main():
    setup_db()
    while True:
        print("\nStudent Grade Management System")
        print("1. Add Student")
        print("2. View All Students")
        print("3. View Report Card")
        print("4. Highest and Lowest Marks")
        print("5. Delete Student")
        print("0. Exit")
        ch = input("Choice: ").strip()

        if ch == "1":
            add_student()
        elif ch == "2":
            show_students()
        elif ch == "3":
            student_report()
        elif ch == "4":
            high_low()
        elif ch == "5":
            remove_student()
        elif ch == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
