import pandas as pd
import os

filePath = "Sales-Export_2019-2020.csv"
outputFile = "sales_cleaned.csv"

df = pd.read_csv(filePath)
df.columns = df.columns.str.strip()

df["order_value_EUR"] = df["order_value_EUR"].str.replace(",", "").str.strip().astype(float)
df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y")

df["profit"] = df["order_value_EUR"] - df["cost"]
df["profit_margin"] = (df["profit"] / df["order_value_EUR"] * 100).round(2)

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["month_name"] = df["date"].dt.strftime("%b")
df["quarter"] = df["date"].dt.quarter.apply(lambda x: f"Q{x}")
df["year_month"] = df["date"].dt.to_period("M").astype(str)

for col in ["country", "category", "device_type"]:
    df[col] = df[col].str.strip().str.title()

df.drop_duplicates(subset="order_id", inplace=True)

print(f"Records: {len(df)}")
print(f"Revenue: €{df['order_value_EUR'].sum():,.2f}")
print(f"Profit: €{df['profit'].sum():,.2f}")
print(f"Avg Margin: {df['profit_margin'].mean():.2f}%")

df.to_csv(outputFile, index=False)
print(f"Saved: {outputFile}")