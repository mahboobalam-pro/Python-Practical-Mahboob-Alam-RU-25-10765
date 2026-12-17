# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np

data = [
    [1001, "2026-11-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-11-02", "South", "Furniture", "Chair", 1, 2500],
    [1003, "2026-11-03", "East", "Electronics", "Keyboard", 3, 900],
    [1004, "2026-11-04", "West", "Stationery", "Notebook", 10, 50],
    [1005, "2026-11-05", "North", "Furniture", "Desk", 1, 7000],
    [1006, "2026-11-06", "South", "Electronics", "Monitor", 2, 8500],
    [1007, "2026-11-07", "East", "Stationery", "Pen", 20, 15],
    [1008, "2026-11-08", "West", "Electronics", "Mouse", 4, 500],
    [1009, "2026-11-09", "North", "Stationery", "File", np.nan, 80],
    [1010, "2026-11-10", "South", "Furniture", "Table", 1, np.nan],
    [1011, "2026-11-11", "East", "Electronics", "Webcam", 2, 1800],
    [1012, "2026-11-12", "West", "Stationery", "Marker", 5, 40],
    [1013, "2026-11-13", "North", "Electronics", "Headset", 2, 1200],
    [1014, "2026-11-14", "South", "Stationery", "Notebook", 8, 50],
    [1015, "2026-11-15", "East", "Furniture", "Chair", 2, 2500],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # Add 2 duplicate rows.

print("Original rows:", len(df))
df = df.drop_duplicates().copy()
print("Rows after removing duplicates:", len(df))

df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units.mul(price)  # Series arithmetic with aligned indexes.

print("\nCleaned data:")
print(df.to_string(index=False))
print("\nloc example (first five rows):")
print(df.loc[df["Total_Sales"] > 1000, ["Order_ID", "Region", "Total_Sales"]].head())
print("\niloc example (first three rows):")
print(df.iloc[:3, :5])
print("\nGrouped summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:")
print(df["Total_Sales"].describe())

output = __import__("pathlib").Path(__file__).with_name("cleaned_sales.csv")
df.to_csv(output, index=False)
print(f"\nSaved cleaned dataset to {output.name}")
