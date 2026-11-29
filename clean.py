import pandas as pd

print('Self Reflection:')

#1

#2

#3

print('Exercise 1:')

df = pd.read_csv('data/messy_sales.csv')

df.info()

df.isnull().sum()

print((df.isnull().mean() * 100).round(2))

#1. some collums have missing values

#2 Orderdate column is object type, should be datetime

#3 some columns have inconsistent data types, e.g. Orderdate, Region, and Product

print('Exercise 2:')

df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

print(df.columns.tolist())


print('Exercise 3:')

print(df.shape)

df = df.dropna(subset=["order_id", "order_date"])

for col in ["unit_price", "quantity_sold"]:
    df[col] = pd.to_numeric(
        df[col].astype("string")
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

for col in ["unit_price", "quantity_sold"]:
    df[col] = df[col].fillna(df[col].mean())

print(df.shape)

print("\nMissing values after cleaning:")
print(df[["order_id", "order_date", "unit_price", "quantity_sold"]].isnull().sum())

