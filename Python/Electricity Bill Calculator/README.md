# Electricity Bill Calculator

A Python CLI application with SQLite storage that calculates progressive slab-wise electricity bills with customizable tariff rates, fixed meter charges, and electricity duty.

## Features
- Generate itemized electricity bills from consumed units (kWh)
- Store and view billing history in SQLite
- View current tariff slabs and charges
- Update tariff slabs, rates, fixed charge, and duty percentage dynamically via user input

## Database Schema (`electricity_bills.db`)
- **slabs**: `slab_id` (PK), `unit_limit`, `rate`
- **charges**: `id` (PK), `fixed_charge`, `tax_percent`
- **bills**: `bill_id` (PK), `meter_no`, `consumer_name`, `units`, `energy_charge`, `fixed_charge`, `tax_amount`, `total_amount`, `billing_date`

## Run
```bash
python main.py
```
