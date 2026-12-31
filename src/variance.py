import sqlite3
import pandas as pd

conn = sqlite3.connect("data/finops.db")
actual = pd.read_sql(
    "SELECT ServiceName, SUM(EffectiveCost) AS Actual "
    "FROM billing GROUP BY ServiceName", conn)
conn.close()

budget = pd.read_csv("inputs/budget.csv")

# Like XLOOKUP, but keeps every service from both sides
report = actual.merge(budget, on="ServiceName", how="outer").fillna(0)
report["Variance"] = report["Actual"] - report["Budget"]

def status(row):
    if row["Budget"] == 0:
        return "No budget"
    if row["Variance"] > 0:
        return "Over"
    return "Within budget"

report["Status"] = report.apply(status, axis=1)
report.round(2).to_csv("reports/variance.csv", index=False)

print("Total budget:", round(report["Budget"].sum(), 2))
print("Total actual:", round(report["Actual"].sum(), 2))
print("Total variance:", round(report["Variance"].sum(), 2))