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
