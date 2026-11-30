# Project 5: Electricity Bill Calculator

## Problem Statement
Create a program that calculates electricity bills based on the number of units consumed. Different unit ranges can have different rates, and the program can generate the final bill with applicable charges.

## Tariff Slabs & Charges
- **0 – 100 units:** Rs. 3.50 / unit
- **101 – 200 units:** Rs. 5.00 / unit
- **201 – 400 units:** Rs. 7.00 / unit
- **Above 400 units:** Rs. 8.50 / unit
- **Fixed Meter Charge:** Rs. 75.00
- **Electricity Duty / Tax:** 5% on Energy Charge

## Features (SQLite + CLI)
- Persistent SQLite storage (`electricity_bills.db`) with `bills` table.
- Progressive slab-wise calculation with itemized bill printout.
- View tariff slab chart and saved billing history.
