# PROJECT REPORT: Electricity Bill Calculator

**Course:** Master of Computer Applications (MCA) — 1st Semester  
**Subject:** Problem Solving Using Python (MCA17400)  
**Technology Stack:** Python 3, SQLite3 (CLI Application)

---

## 1. Abstract
The **Electricity Bill Calculator** is a Python CLI system backed by SQLite that computes electricity bills using progressive unit-range tariff slabs, fixed meter charges, and electricity duty. Users can generate itemized receipts, view saved billing history, and customize tariff slabs directly from the menu.

## 2. Problem Statement
Create a program that calculates electricity bills based on the number of units consumed. Different unit ranges can have different rates, and the program can generate the final bill with applicable charges.

## 3. Objectives
- Implement accurate progressive slab-wise energy charge calculation.
- Store tariff slabs, fixed charges, tax percentage, and generated bills in SQLite (`electricity_bills.db`).
- Allow dynamic tariff configuration through user input without modifying source code.
- Print clear itemized receipts showing slab-wise breakdown and total payable amount.

## 4. System Requirements
- **Software:** Python 3.x, SQLite3 (`sqlite3` and `datetime` modules).
- **Hardware:** Standard PC/Laptop with 2 GB RAM and 50 MB free disk space.

## 5. Database Design
| Table | Columns | Purpose |
|---|---|---|
| `slabs` | `slab_id`, `unit_limit`, `rate` | Progressive unit spans and per-unit rates |
| `charges` | `id`, `fixed_charge`, `tax_percent` | Fixed meter charge and duty percentage |
| `bills` | `bill_id`, `meter_no`, `consumer_name`, `units`, `energy_charge`, `fixed_charge`, `tax_amount`, `total_amount`, `billing_date` | Saved consumer bill history |

## 6. Algorithm / Working Steps
1. Initialize `slabs`, `charges`, and `bills` tables and seed default tariff/sample bill if empty.
2. On **Generate Bill**, read Meter No, Consumer Name, and non-negative Units Consumed.
3. Iterate through `slabs` in order, allocating units up to each `unit_limit` (`-1` for remaining units) and summing `used * rate`.
4. Add `fixed_charge` and `tax = energy_charge * (tax_percent / 100)`, print itemized receipt, and save to `bills`.

## 7. Sample Output
```text
Electricity Bill Receipt
Meter No: MTR-300   Consumer: Ravi   Units: 180.0
Range          Units    Rate     Amount
1-100          100.0    4.00     400.00
101-180        80.0     6.00     480.00
Energy Charge    : Rs. 880.00
Fixed Charge     : Rs. 50.00
Duty (5.0%)      : Rs. 44.00
Total Payable    : Rs. 974.00
```

## 8. Conclusion & Future Scope
The calculator accurately models real-world tiered electricity billing with persistent SQLite configuration and history. Future enhancements can include PDF invoice export and late-payment surcharge support.
