import os
import sqlite3
from datetime import datetime

# Database file stored in the same folder as main.py
folder = os.path.dirname(os.path.abspath(__file__))
db_file = os.path.join(folder, "electricity_bills.db")


def connect_db():
    return sqlite3.connect(db_file)


def setup_db():
    # Create tables for tariff slabs, fixed charges/tax, and saved bills
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS slabs (
            slab_id INTEGER PRIMARY KEY AUTOINCREMENT,
            unit_limit REAL NOT NULL,
            rate REAL NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS charges (
            id INTEGER PRIMARY KEY,
            fixed_charge REAL NOT NULL,
            tax_percent REAL NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS bills (
            bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
            meter_no TEXT NOT NULL,
            consumer_name TEXT NOT NULL,
            units REAL NOT NULL,
            energy_charge REAL NOT NULL,
            fixed_charge REAL NOT NULL,
            tax_amount REAL NOT NULL,
            total_amount REAL NOT NULL,
            billing_date TEXT NOT NULL
        )
    """)

    # Add default tariff slabs on first run (-1 means all remaining units)
    if cur.execute("SELECT COUNT(*) FROM slabs").fetchone()[0] == 0:
        default_slabs = [(100, 3.50), (100, 5.00), (200, 7.00), (-1, 8.50)]
        for limit, rate in default_slabs:
            cur.execute("INSERT INTO slabs (unit_limit, rate) VALUES (?, ?)", (limit, rate))

    if cur.execute("SELECT COUNT(*) FROM charges").fetchone()[0] == 0:
        cur.execute("INSERT INTO charges (id, fixed_charge, tax_percent) VALUES (1, 75.0, 5.0)")
    conn.commit()

    # Add one sample bill on first run
    if cur.execute("SELECT COUNT(*) FROM bills").fetchone()[0] == 0:
        energy, fixed, tax, total, _ = compute_bill(250)
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        cur.execute(
            """INSERT INTO bills
               (meter_no, consumer_name, units, energy_charge, fixed_charge, tax_amount, total_amount, billing_date)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            ("MTR-1001", "Abhishek Kumar", 250, energy, fixed, tax, total, now),
        )
        conn.commit()

    conn.close()


def read_tariff():
    conn = connect_db()
    slabs = conn.execute("SELECT unit_limit, rate FROM slabs ORDER BY slab_id").fetchall()
    fixed_charge, tax_percent = conn.execute("SELECT fixed_charge, tax_percent FROM charges WHERE id = 1").fetchone()
    conn.close()
    return slabs, fixed_charge, tax_percent


def compute_bill(units):
    # Calculate slab-by-slab energy charge, fixed charge, and tax
    slabs, fixed_charge, tax_percent = read_tariff()
    remaining = units
    energy = 0.0
    parts = []
    start = 1

    for limit, rate in slabs:
        if remaining <= 0:
            break

        if limit < 0:
            used = remaining
        else:
            used = min(remaining, limit)

        cost = used * rate
        end = start + used - 1
        parts.append((f"{int(start)}-{int(end)}", used, rate, cost))

        energy += cost
        remaining -= used
        start += used

    tax = round(energy * (tax_percent / 100.0), 2)
    total = round(energy + fixed_charge + tax, 2)
    return round(energy, 2), fixed_charge, tax, total, parts


def generate_bill():
    meter_no = input("Meter No: ").strip().upper()
    name = input("Consumer Name: ").strip()
    if meter_no == "" or name == "":
        print("Meter No and Name required.")
        return

    try:
        units = float(input("Units Consumed: ").strip())
        if units < 0:
            print("Units cannot be negative.")
            return
    except ValueError:
        print("Invalid units.")
        return

    energy, fixed, tax, total, parts = compute_bill(units)
    _, _, tax_pct = read_tariff()

    print("\nElectricity Bill Receipt")
    print(f"Meter No: {meter_no}   Consumer: {name}   Units: {units:.1f}")
    print("Range          Units    Rate     Amount")
    for rng, u, r, c in parts:
        print(f"{rng:<14} {u:<8.1f} {r:<8.2f} {c:.2f}")
    print(f"Energy Charge    : Rs. {energy:.2f}")
    print(f"Fixed Charge     : Rs. {fixed:.2f}")
    print(f"Duty ({tax_pct:.1f}%)      : Rs. {tax:.2f}")
    print(f"Total Payable    : Rs. {total:.2f}")

    # Save generated bill to database
    conn = connect_db()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn.execute(
        """INSERT INTO bills
           (meter_no, consumer_name, units, energy_charge, fixed_charge, tax_amount, total_amount, billing_date)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (meter_no, name, units, energy, fixed, tax, total, now),
    )
    conn.commit()
    conn.close()
    print("Bill saved.")


def show_bills():
    conn = connect_db()
    rows = conn.execute(
        "SELECT bill_id, meter_no, consumer_name, units, total_amount, billing_date FROM bills ORDER BY bill_id DESC"
    ).fetchall()
    conn.close()

    if len(rows) == 0:
        print("No bills found.")
        return

    print("\nID   Meter No   Consumer           Units    Total (Rs.)  Date")
    for bid, mtr, name, u, tot, dt in rows:
        print(f"{bid:<4} {mtr:<10} {name[:17]:<18} {u:<8.1f} {tot:<12.2f} {dt}")


def show_tariff():
    slabs, fixed, tax_pct = read_tariff()
    print("\nCurrent Tariff Slabs")
    start = 1
    for limit, rate in slabs:
        if limit < 0:
            print(f"  Above {int(start - 1)} units : Rs. {rate:.2f} / unit")
        else:
            end = start + limit - 1
            print(f"  {int(start)} to {int(end)} units  : Rs. {rate:.2f} / unit")
            start = end + 1
    print(f"  Fixed Charge : Rs. {fixed:.2f}   Duty: {tax_pct:.1f}%")


def update_tariff():
    try:
        n = int(input("Number of slabs: ").strip())
        if n <= 0:
            print("Need at least 1 slab.")
            return

        new_slabs = []
        for i in range(1, n + 1):
            if i < n:
                limit = float(input(f"Slab {i} unit span: ").strip())
                if limit <= 0:
                    print("Span must be > 0.")
                    return
            else:
                limit = -1

            rate = float(input(f"Slab {i} rate (Rs./unit): ").strip())
            if rate < 0:
                print("Rate cannot be negative.")
                return
            new_slabs.append((limit, rate))

        fixed = float(input("Fixed Meter Charge (Rs.): ").strip())
        tax_pct = float(input("Electricity Duty (%): ").strip())
        if fixed < 0 or tax_pct < 0:
            print("Charges cannot be negative.")
            return
    except ValueError:
        print("Invalid input.")
        return

    conn = connect_db()
    conn.execute("DELETE FROM slabs")
    for limit, rate in new_slabs:
        conn.execute("INSERT INTO slabs (unit_limit, rate) VALUES (?, ?)", (limit, rate))
    conn.execute("UPDATE charges SET fixed_charge = ?, tax_percent = ? WHERE id = 1", (fixed, tax_pct))
    conn.commit()
    conn.close()
    print("Tariff updated.")


def main():
    setup_db()
    while True:
        print("\nElectricity Bill Calculator")
        print("1. Generate Bill")
        print("2. View Bill History")
        print("3. View Tariff Slabs")
        print("4. Update Tariff Slabs")
        print("0. Exit")
        ch = input("Choice: ").strip()

        if ch == "1":
            generate_bill()
        elif ch == "2":
            show_bills()
        elif ch == "3":
            show_tariff()
        elif ch == "4":
            update_tariff()
        elif ch == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
