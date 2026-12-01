# ELECTRICITY BILL CALCULATOR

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
The **Electricity Bill Calculator** is a database-driven Python CLI utility billing engine backed by SQLite3 (`electricity_bills.db`). It reads progressive tariff slabs (`slabs`), fixed meter charges and electricity duty (`charges`), computes itemized energy charges slab-by-slab via `compute_bill(units)`, prints consumer receipts, and stores bill history (`bills`).

**Keywords:** Electricity Billing, Tariff Slabs, Meter Receipt, Python, SQLite3, Duty Calculation

---

## Chapter 1 & 2: Introduction & Objectives
- **Problem Statement:** Build a Python program that calculates electricity bills based on units consumed across progressive unit ranges with distinct rates, fixed charges, and tax, generating an itemized bill receipt.
- **Objectives:** Store tariff slabs dynamically in SQLite3 (`-1` sentinel for top unbounded slab), compute itemized slab charges cleanly, persist receipts, and allow live tariff updates.

---

## Chapter 3 & 4: Planning & Requirements
| ID | Functional Requirement |
|---|---|
| FR1 | Generate itemized bill receipt for Meter No, Consumer Name, and `Units >= 0`. |
| FR2 | Compute slab-by-slab energy charge, fixed meter charge (`Rs. 75`), and duty (`5%`). |
| FR3 | Save generated bills into `bills` and list bill history newest-first. |
| FR4 | View configured tariff slabs and update slabs/charges dynamically via CLI. |

---

## Chapter 5: System Flow
```mermaid
flowchart TD
    A[Start] --> B[Read Slabs & Charges from electricity_bills.db]
    B --> C[Loop Slabs: used = min remaining, limit]
    C --> D[Accumulate energy += used * rate]
    D --> E[Compute tax = energy * tax_percent / 100]
    E --> F[Total = energy + fixed_charge + tax]
    F --> G[Print Receipt & Save to bills]
```

---

## Chapter 6: Proposed Design
### 6.1 Database Tables (`electricity_bills.db`)
- `slabs(slab_id INTEGER PRIMARY KEY AUTOINCREMENT, unit_limit REAL NOT NULL, rate REAL NOT NULL)`
- `charges(id INTEGER PRIMARY KEY, fixed_charge REAL NOT NULL, tax_percent REAL NOT NULL)`
- `bills(bill_id INTEGER PRIMARY KEY AUTOINCREMENT, meter_no TEXT, consumer_name TEXT, units REAL, energy_charge REAL, fixed_charge REAL, tax_amount REAL, total_amount REAL, billing_date TEXT)`

### 6.2 Default Tariff Slabs
| Range | Span | Rate |
|---|---|---|
| `1–100` units | `100` | `Rs. 3.50 / unit` |
| `101–200` units | `100` | `Rs. 5.00 / unit` |
| `201–400` units | `200` | `Rs. 7.00 / unit` |
| `Above 400` units | `Unlimited (-1)` | `Rs. 8.50 / unit` |

---

## Chapter 7: Experimental Result
### 7.1 Verified Execution Output (250 Units)
```text
Choice: 1 -> Meter No: MTR-2045 | Consumer: Abhishek Ray | Units: 250
Electricity Bill Receipt
Meter No: MTR-2045   Consumer: Abhishek Ray   Units: 250.0
Range          Units    Rate     Amount
1-100          100.0    3.50     350.00
101-200        100.0    5.00     500.00
201-250        50.0     7.00     350.00
Energy Charge    : Rs. 1200.00
Fixed Charge     : Rs. 75.00
Duty (5.0%)      : Rs. 60.00
Total Payable    : Rs. 1335.00
Bill saved.
```

### 7.2 Executed Test Cases
| Test ID | Scenario | Observed Result | Status |
|---|---|---|---|
| TC01 | View tariff slabs (`3`) | Shows 4 slabs, `Rs. 75.00` fixed, `5.0%` duty | PASS |
| TC02 | View initial bill history (`2`) | Displays seeded `MTR-1001` (`Rs. 1335.00`) | PASS |
| TC03 | Generate 250-unit bill (`1`) | Outputs `Rs. 1335.00` breakdown & saves ID 2 | PASS |
| TC04 | Reject negative units | Prints `Units cannot be negative.` cleanly | PASS |

---

## Chapter 8 & 9: Future Scope & Conclusion
- **Future Scope:** Multi-category tariffs (Domestic/Commercial), payment tracking, PDF invoice export, and web UI.
- **Conclusion:** Implements flexible database-driven utility slab billing cleanly in Python 3 + SQLite3. Full formatted report: [Electricity_Bill_Calculator_BWU_Project_Report.pdf](Electricity_Bill_Calculator_BWU_Project_Report.pdf).
