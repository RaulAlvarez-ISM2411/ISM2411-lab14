# Self-Reflection Q's
# 1. The most ambiguous decision was filling missing quantities with the mean. I would need more information about why the quantities were missing to know whether the mean was a reasonable replacement or whether those rows should have been flagged or removed instead.
# 2. My comments explain why I made the cleaning decisions. I removed rows missing order IDs or dates because those orders would be difficult to track. I kept negative revenue because it could represent returns or refunds. I also removed the quantity of 9999 because it was a placeholder, not a real sale.
# 3. The most unexpected finding was that 65 dates could not be converted into valid dates. I also found 46 duplicate rows and 3 orders with the placeholder quantity of 9999.


import pandas as pd

# EXERCISE 1
# 1. Customer ID has 362 missing values (7.54% of the dataset).
# 2. Region has 111 missing values (2.31% of the dataset).
# 3. Unit Price is stored as text instead of a numeric data type.
# 4. Order Date is also stored as text instead of datetime.

df = pd.read_csv("data/messy_sales.csv")

print("FIRST FIVE ROWS:")
print(df.head())

print("\nDATA INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())


# EXERCISE 2

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nUPDATED COLUMN NAMES:")
print(df.columns.tolist())


# EXERCISE 3

print("\nSHAPE BEFORE CLEANING:")
print(df.shape)

df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

df = df.dropna(subset=["order_id", "order_date"])

print("\nSHAPE AFTER CLEANING:")
print(df.shape)

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())



# EXERCISE 4
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("\nINVALID DATES:")
print(df["order_date"].isna().sum())

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print("\nUPDATED DATA TYPES:")
print(df.dtypes)

print("\nFIRST FIVE REVENUE VALUES:")
print(df[["unit_price", "quantity_sold", "revenue"]].head())


# EXERCISE 5

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nSHAPE AFTER REMOVING DUPLICATES:")
print(df.shape)


# EXERCISE 6

print("\nDESCRIPTIVE STATISTICS:")
print(df.describe())

# The negative minimum revenue may represent product returns or refunds,
# so negative revenue should remain in the dataset.
# The maximum revenue of $59,994 is unusually high compared with
# the median revenue of $145.49 and may represent an unusual order or data error.

print("\nROWS WITH QUANTITY 9999:")
print(df[df["quantity_sold"] == 9999])

df = df[df["quantity_sold"] != 9999]

print("\nSHAPE AFTER REMOVING 9999 PLACEHOLDERS:")
print(df.shape)

# EXERCISE 7

print("\nSAVED CLEAN DATA TO data/clean_sales.csv")

print("\nRELOADED DATA WITHOUT PARSE DATES:")
check_df = pd.read_csv("data/clean_sales.csv")
check_df.info()

print("\nRELOADED DATA WITH PARSE DATES:")
check_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
check_df.info()