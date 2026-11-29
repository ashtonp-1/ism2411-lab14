import pandas as pd

print('Self Reflection:')

#1 Missing valuses are annoying, the missing values could skew the information in some other direction

#2 I think so, theres the comment block of course but also context clues in the code

#3 That negitive numbers could be represented by returns, maybe i didnt think that far ahead in a business sense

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

# Print shape before removing rows

print(df.shape)

# remove rows with missing values in order_id and order_date columns

df = df.dropna(subset=["order_id", "order_date"])

# Remove currency symbols and commas from unit_price and quantity_sold 
# Invalid values will be converted to NaN

for col in ["unit_price", "quantity_sold"]:
    df[col] = pd.to_numeric(
        df[col].astype("string")
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

# Fill missing numeric values with their column means.

for col in ["unit_price", "quantity_sold"]:
    df[col] = df[col].fillna(df[col].mean())

# Print shape after removing rows

print(df.shape)

# Check missing values in the targeted columns

print("\nMissing values after cleaning:")
print(df[["order_id", "order_date", "unit_price", "quantity_sold"]].isnull().sum())

print('Exercise 4:')

df.order_date = pd.to_datetime(df.order_date, errors='coerce')

print('dates converted to NaT:', df["order_date"].isna().sum())

df['unit_price'] = df.unit_price.astype(float)

df['quantity_sold'] = df.quantity_sold.astype(int)

df['revenue'] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

print('Exercise 5:')

print('Number of duplicated rows', df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

print('Exercise 6:')

print(df.describe())

#1. quantity_sold 9999.0000 must be a mistake from human error

#2 Negitive numbers are likly customer returns and refunds 

df = df[df["quantity_sold"] != 9999]

print(df.shape)

print('Exercise 7:')

df.to_csv("data/clean_sales.csv", index=False)

df.to_csv('data/clean_sales.csv')

df_check = pd.read_csv("data/clean_sales.csv")
df_check.info()

df_check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df_check.info()

