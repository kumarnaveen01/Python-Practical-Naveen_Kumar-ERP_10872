#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 5, Q.No. 5.1

import pandas as pd
import numpy as np

# Create DataFrame
data = {
    "Order_ID": range(101, 116),
    "Date": pd.date_range("2026-01-01", periods=15),
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food"],
    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
                "Shirt", "Rice", "Mobile", "Jeans", "Wheat"],
    "Units_Sold": [5, 10, np.nan, 8, 12, 15, 6, 9,
                   20, 7, 11, 14, 4, 13, 16],
    "Unit_Price": [500, 200, 100, np.nan, 300, 150, 600,
                   250, 80, 500, 200, 100, 700, 300, 150]
}

df = pd.DataFrame(data)

# Add 2 duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median())

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median())

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0])

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0])

df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0])

# Series arithmetic and alignment
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

# loc indexing
print("\nNorth Region Sales:")
print(df.loc[df["Region"] == "North"])

# iloc indexing
print("\nFirst 5 Records:")
print(df.iloc[:5])

# Group by Region
print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]))

# Group by Category
print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]))

# Statistical Summary
print("\nStatistical Description:")
print(df.describe())

# Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned Data Saved Successfully!")
