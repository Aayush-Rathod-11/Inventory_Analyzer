# 📦 SCM Inventory & Procure-to-Pay Analyzer

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![Domain](https://img.shields.io/badge/Domain-Supply%20Chain%20Management-green)

A beginner-friendly Python project that simulates ERP supply chain data (similar to **Microsoft Dynamics 365 SCM**) and analyses inventory, vendors and sales.

> ℹ️ All data is **simulated** (fixed random seed) for learning SCM processes. It is not real company data.

---

## 🎯 Problem Statement

A growing manufacturing company manages purchasing, stock and sales in an ERP system, but faces three everyday problems:

- 📉 **Stock-outs:** items run out because nobody is alerted before stock falls too low.
- 🚚 **Late deliveries:** some vendors deliver after the promised date, and there is no easy way to compare them.
- 💰 **No item priority:** every item gets equal attention, even though a few items bring most of the revenue.

## ✅ What This Project Solves

| 🔧 SCM Process | ❓ Question | 💡 Solution in this project |
|---|---|---|
| 🏬 Inventory Management | Which items must be reordered, and how much? | Compares stock with reorder point and suggests an order quantity |
| 🛒 Procure to Pay | Which vendors deliver on time? | Calculates on-time delivery %, average delivery days and spend per vendor |
| 💵 Order to Cash | Which items matter most? | ABC analysis ranks items by revenue (A = top ~70%, B = next 20%, C = rest) |

## 🗂️ Dataset (Simulated)

- 📋 **10 items** with unit cost, stock on hand and reorder point
- 🏭 **4 vendors**
- 🧾 **60 purchase orders** (quantity, promised vs actual delivery days)
- 🛍️ **200 sales orders**

## ⚙️ How It Works

1. Create master data (items, vendors, warehouse stock)
2. Generate purchase orders and sales orders
3. Run the three analyses with Pandas
4. Save results as CSV files and a dashboard chart

## 📊 Output

| File | Content |
|---|---|
| `reorder_alerts.csv` | Items below reorder point + suggested order quantity |
| `vendor_performance.csv` | On-time %, delivery days, spend per vendor |
| `abc_analysis.csv` | Item classes A / B / C |
| `scm_dashboard.png` | Stock vs reorder point, vendor on-time %, ABC chart |

![Dashboard](scm_dashboard.png)

## 🔍 Sample Results

- 🚨 5 of 10 items are below their reorder point (e.g., Motor, Copper Wire, Battery)
- ⭐ Class A items: Motor, Circuit Board, LED Panel
- 🚚 On-time delivery ranges from about 31% to 40% across vendors, so all vendors need improvement

## 🚀 How to Run

```bash
git clone https://github.com/Aayush-Rathod-11/SCM-Inventory-Analyzer.git
cd SCM-Inventory-Analyzer
pip install -r requirements.txt
python scm_analysis.py
```

## 🛠️ Tech Stack

🐍 Python • 🐼 Pandas • 🔢 NumPy • 📈 Matplotlib

## 🔮 Future Improvements

- Connect real data from Excel / SQL
- Build a Power BI dashboard
- Add demand forecasting

## 👤 Author

**Aayush Rathod**
🔗 [GitHub](https://github.com/Aayush-Rathod-11) • 💼 [LinkedIn](https://www.linkedin.com/in/aayush-rathod-54b806339)
