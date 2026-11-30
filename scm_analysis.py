"""
SCM Inventory & Procure-to-Pay Analyzer
Simulates a small ERP dataset (like D365 SCM) and analyses:
  1. Inventory reorder alerts   (Inventory Management)
  2. Vendor on-time delivery    (Procure to Pay)
  3. ABC analysis of items      (Order to Cash)
Run:  python scm_analysis.py      Needs: pandas, numpy, matplotlib
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)          # fixed seed -> same result every run

# ---------- 1. Master data: Items, Vendors, Warehouse stock ----------
items = pd.DataFrame({
    "item_id": [f"ITM{i:03d}" for i in range(1, 11)],
    "item_name": ["Steel Bolt", "Copper Wire", "Circuit Board", "Plastic Case", "Battery",
                  "LED Panel", "Motor", "Sensor", "Cable Set", "Packaging Box"],
    "unit_cost": [5, 40, 120, 15, 60, 90, 250, 70, 25, 8],
    "on_hand": [120, 30, 15, 200, 25, 40, 8, 22, 90, 300],       # warehouse stock
    "reorder_point": [100, 50, 20, 150, 40, 30, 15, 30, 60, 200],
})
vendors = ["Alpha Supplies", "Beta Traders", "Gamma Industries", "Delta Components"]
items["vendor"] = rng.choice(vendors, len(items))

# ---------- 2. Purchase Orders (Procure to Pay) ----------
n_po = 60
po = pd.DataFrame({
    "po_id": [f"PO{i:04d}" for i in range(1, n_po + 1)],
    "item_id": rng.choice(items["item_id"], n_po),
    "qty": rng.integers(20, 200, n_po),
    "order_date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 150, n_po), "D"),
})
po = po.merge(items[["item_id", "vendor", "unit_cost"]], on="item_id")
po["promised_days"] = 7
po["actual_days"] = rng.integers(4, 15, len(po))                 # actual delivery time
po["on_time"] = po["actual_days"] <= po["promised_days"]
po["po_value"] = po["qty"] * po["unit_cost"]

# ---------- 3. Sales Orders (Order to Cash) ----------
n_so = 200
so = pd.DataFrame({
    "so_id": [f"SO{i:04d}" for i in range(1, n_so + 1)],
    "item_id": rng.choice(items["item_id"], n_so),
    "qty": rng.integers(1, 30, n_so),
})
so = so.merge(items[["item_id", "item_name", "unit_cost"]], on="item_id")
so["revenue"] = so["qty"] * so["unit_cost"] * 1.3                # 30% margin

# ---------- Analysis A: Reorder alerts ----------
items["status"] = np.where(items["on_hand"] < items["reorder_point"], "REORDER", "OK")
items["suggested_order_qty"] = np.where(
    items["status"] == "REORDER", (items["reorder_point"] * 2 - items["on_hand"]), 0)
alerts = items[items["status"] == "REORDER"][
    ["item_id", "item_name", "vendor", "on_hand", "reorder_point", "suggested_order_qty"]]

# ---------- Analysis B: Vendor performance ----------
vendor_perf = po.groupby("vendor").agg(
    total_orders=("po_id", "count"),
    total_spend=("po_value", "sum"),
    avg_delivery_days=("actual_days", "mean"),
    on_time_pct=("on_time", lambda s: round(s.mean() * 100, 1)),
).round(1).sort_values("on_time_pct", ascending=False).reset_index()

# ---------- Analysis C: ABC classification ----------
abc = so.groupby(["item_id", "item_name"])["revenue"].sum().sort_values(ascending=False).reset_index()
abc["cum_pct"] = abc["revenue"].cumsum() / abc["revenue"].sum() * 100
abc["class"] = pd.cut(abc["cum_pct"], [0, 70, 90, 100.01], labels=["A", "B", "C"])

# ---------- Save outputs ----------
alerts.to_csv("reorder_alerts.csv", index=False)
vendor_perf.to_csv("vendor_performance.csv", index=False)
abc.round(1).to_csv("abc_analysis.csv", index=False)

fig, ax = plt.subplots(1, 3, figsize=(16, 4.5))
ax[0].bar(items["item_name"], items["on_hand"], color="#4C78A8", label="On hand")
ax[0].plot(items["item_name"], items["reorder_point"], "r_", markersize=18, mew=3, label="Reorder point")
ax[0].set_title("Stock vs Reorder Point"); ax[0].tick_params(axis="x", rotation=60); ax[0].legend()
ax[1].bar(vendor_perf["vendor"], vendor_perf["on_time_pct"], color="#59A14F")
ax[1].set_title("Vendor On-Time Delivery %"); ax[1].tick_params(axis="x", rotation=30)
colors = abc["class"].map({"A": "#E15759", "B": "#F28E2B", "C": "#76B7B2"})
ax[2].bar(abc["item_name"], abc["revenue"], color=colors)
ax[2].set_title("ABC Analysis (Revenue)"); ax[2].tick_params(axis="x", rotation=60)
plt.tight_layout(); plt.savefig("scm_dashboard.png", dpi=130)

# ---------- Print summary ----------
print("=== ITEMS TO REORDER ===");  print(alerts.to_string(index=False))
print("\n=== VENDOR PERFORMANCE ==="); print(vendor_perf.to_string(index=False))
print("\n=== ABC ANALYSIS ===");      print(abc.round(1).to_string(index=False))
print(f"\nTotal PO spend: {po.po_value.sum():,.0f} | Total sales revenue: {so.revenue.sum():,.0f}")
print("Saved: reorder_alerts.csv, vendor_performance.csv, abc_analysis.csv, scm_dashboard.png")
