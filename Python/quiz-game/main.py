import os
import sqlite3
from datetime import datetime

# Database file stored in the same folder as main.py
folder = os.path.dirname(os.path.abspath(__file__))
db_file = os.path.join(folder, "quiz_game.db")


def connect_db():
    return sqlite3.connect(db_file)


def setup_db():
    # Create questions and scores tables
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prompt TEXT NOT NULL,
            opt_a TEXT NOT NULL,
            opt_b TEXT NOT NULL,
            opt_c TEXT NOT NULL,
            opt_d TEXT NOT NULL,
            correct_opt TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            played_at TEXT NOT NULL
        )
    """)

    # Add default questions only on first run
    cur.execute("SELECT COUNT(*) FROM questions")
    if cur.fetchone()[0] == 0:
        mcqs = [
            ("Which keyword defines a function in Python?", "func", "def", "function", "define", "B"),
            ("Which data type is immutable in Python?", "list", "dict", "set", "tuple", "D"),
            ("What does SQL stand for?", "Structured Query Language", "Simple Query Logic", "System Queue Link", "None", "A"),
            ("Which module provides SQLite support in Python?", "pymysql", "sqlite3", "dbapi", "sqlconnect", "B"),
            ("What is the output of len([1, 2, 3])?", "2", "3", "4", "Error", "B"),
        ]
        for q in mcqs:
            cur.execute(
                "INSERT INTO questions (prompt, opt_a, opt_b, opt_c, opt_d, correct_opt) VALUES (?, ?, ?, ?, ?, ?)",
                q,
            )

    conn.commit()
    conn.close()


def play_quiz():
    name = input("Your Name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return

    conn = connect_db()
    questions = conn.execute("SELECT prompt, opt_a, opt_b, opt_c, opt_d, correct_opt FROM questions").fetchall()

    if len(questions) == 0:
        print("No questions found. Add some questions first.")
        conn.close()
        return

    score = 0
    total = len(questions)
    print(f"\nStarting quiz for {name} ({total} questions)")

    # Ask each question one by one
    num = 1
    for prompt, a, b, c, d, correct in questions:
        print(f"\nQ{num}. {prompt}")
        print(f"  A. {a}")
        print(f"  B. {b}")
        print(f"  C. {c}")
        print(f"  D. {d}")

        while True:
            ans = input("Answer (A/B/C/D): ").strip().upper()
            if ans in ("A", "B", "C", "D"):
                break
            print("Enter A, B, C, or D.")

        if ans == correct:
            print("Correct")
            score += 1
        else:
            print(f"Wrong, answer is {correct}")
        num += 1

    percent = (score / total) * 100
    result = "PASS" if percent >= 50 else "TRY AGAIN"
    print(f"\nFinal Result: {name} scored {score}/{total} ({percent:.1f}%) - {result}")

    # Save player score to database
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn.execute(
        "INSERT INTO scores (player_name, score, total, played_at) VALUES (?, ?, ?, ?)",
        (name, score, total, now),
    )
    conn.commit()
    conn.close()


def add_question():
    prompt = input("Question: ").strip()
    a = input("Option A: ").strip()
    b = input("Option B: ").strip()
    c = input("Option C: ").strip()
    d = input("Option D: ").strip()
    correct = input("Correct Option (A/B/C/D): ").strip().upper()

    if prompt == "" or a == "" or b == "" or c == "" or d == "" or correct not in ("A", "B", "C", "D"):
        print("Invalid input.")
        return

    conn = connect_db()
    conn.execute(
        "INSERT INTO questions (prompt, opt_a, opt_b, opt_c, opt_d, correct_opt) VALUES (?, ?, ?, ?, ?, ?)",
        (prompt, a, b, c, d, correct),
    )
    conn.commit()
    conn.close()
    print("Question added.")


def remove_question():
    conn = connect_db()
    rows = conn.execute("SELECT id, prompt FROM questions ORDER BY id").fetchall()

    if len(rows) == 0:
        print("No questions found.")
        conn.close()
        return

    for qid, prompt in rows:
        print(f"{qid}. {prompt}")

    try:
        qid = int(input("Question ID to delete: ").strip())
    except ValueError:
        print("Invalid ID.")
        conn.close()
        return

    cur = conn.execute("DELETE FROM questions WHERE id = ?", (qid,))
    conn.commit()
    conn.close()

    if cur.rowcount > 0:
        print("Question deleted.")
    else:
        print("ID not found.")


def show_scores():
    conn = connect_db()
    rows = conn.execute(
        "SELECT player_name, score, total, played_at FROM scores ORDER BY score DESC, id DESC LIMIT 10"
    ).fetchall()
    conn.close()

    if len(rows) == 0:
        print("No scores yet.")
        return

    print("\nPlayer               Score    Date")
    for name, sc, tot, dt in rows:
        print(f"{name[:19]:<20} {sc}/{tot:<6} {dt}")


def main():
    setup_db()
    while True:
        print("\nQuiz Game")
        print("1. Play Quiz")
        print("2. View Scores")
        print("3. Add Question")
        print("4. Delete Question")
        print("0. Exit")
        ch = input("Choice: ").strip()

        if ch == "1":
            play_quiz()
        elif ch == "2":
            show_scores()
        elif ch == "3":
            add_question()
        elif ch == "4":
            remove_question()
        elif ch == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
