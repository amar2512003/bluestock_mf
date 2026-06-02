import pandas as pd

df = pd.read_csv(
    "data/raw/fund_master.csv"
)

print("Rows:", len(df))

print(
    "Fund Houses:",
    df["fund_house"].nunique()
)

print(
    "Categories:",
    df["category"].nunique()
)

print(
    "Sub Categories:",
    df["sub_category"].nunique()
)

print(
    df["risk_grade"].value_counts()
)