# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

rows = [
    (1001, "2026-01-05", "North", "Electronics", "Laptop", 3, 55000),
    (1002, "2026-01-07", "South", "Electronics", "Phone", 5, 20000),
    (1003, "2026-01-09", "East", "Furniture", "Chair", 10, 3500),
    (1004, "2026-01-12", "West", "Furniture", "Desk", np.nan, 8000),
    (1005, "2026-01-15", "North", "Stationery", "Pen Box", 50, 120),
    (1006, "2026-01-18", None, "Electronics", "Tablet", 4, 30000),
    (1007, "2026-01-20", "South", "Stationery", "Notebook", 80, 45),
    (1008, "2026-01-22", "East", "Electronics", "Phone", 2, np.nan),
    (1009, "2026-01-25", "West", "Furniture", "Chair", 6, 3500),
    (1010, "2026-01-28", "North", None, "Desk", 3, 8000),
    (1011, "2026-02-01", "South", "Electronics", "Laptop", 2, 55000),
    (1012, "2026-02-04", "East", "Stationery", "Pen Box", 40, 120),
    (1013, "2026-02-07", "West", "Electronics", "Tablet", 3, 30000),
    (1014, "2026-02-10", "North", "Furniture", "Chair", 8, 3500),
    (1015, "2026-02-14", "South", "Stationery", "Notebook", 60, 45),
]
df = pd.DataFrame(rows, columns=["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"])
df = pd.concat([df, df.iloc[[2, 6]]], ignore_index=True)       # 2 duplicate rows
print("Raw shape:", df.shape, "| Duplicates:", df.duplicated().sum())
print("Missing values:\n", df.isna().sum())

df = df.drop_duplicates().reset_index(drop=True)
for col in ("Units_Sold", "Unit_Price"):
    df[col] = df[col].fillna(df[col].median())
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])
df["Date"] = pd.to_datetime(df["Date"])
print("\nAfter cleaning:", df.shape, "| Missing:", df.isna().sum().sum())

# Series arithmetic with index alignment
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total = units * price                                          # aligned on Order_ID
df["Total_Sales"] = df["Order_ID"].map(total)

print("\nHigh-value orders (loc):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4])

print("\nSales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:")
print(df.describe())
