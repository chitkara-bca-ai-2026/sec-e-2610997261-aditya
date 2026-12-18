import pandas as pd

# 1. Load the Sales CSV Dataset
df = pd.read_csv('./Lab_29/sales_data.csv')
print(df)
print(df.shape)
print(df.head())

# 2. Filter by Minimum Amount
min_amt = float(input("Enter minimum amount: "))
res_amt = df[df["Amount"] >= min_amt]

if len(res_amt) > 0:
    print(res_amt)
    print("Count:", len(res_amt))
else:
    print("No matching rows found.")

# 3. Filter by City & Amount (Combined Condition)
city = input("Enter city: ")
res_city_amt = df[(df["City"] == city) & (df["Amount"] >= min_amt)]

if len(res_city_amt) > 0:
    print(res_city_amt)
else:
    print("No matching rows found.")