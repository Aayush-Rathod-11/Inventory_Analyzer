# SCM Inventory & Procure-to-Pay Analyzer

A small Python project that simulates ERP supply chain data (like Dynamics 365 SCM) and analyses it.
All data is **simulated** (fixed random seed), created for learning SCM processes.

## What it does
| SCM Process | Analysis |
|---|---|
| Inventory Management | Reorder-point alerts + suggested order quantity |
| Procure to Pay | Vendor on-time delivery %, avg delivery days, spend (60 purchase orders) |
| Order to Cash | ABC classification of items by revenue (200 sales orders) |

## Run
```
pip install -r requirements.txt
python scm_analysis.py
```

## Output
- `reorder_alerts.csv`, `vendor_performance.csv`, `abc_analysis.csv`
- `scm_dashboard.png`

## Tech
Python, Pandas, NumPy, Matplotlib
