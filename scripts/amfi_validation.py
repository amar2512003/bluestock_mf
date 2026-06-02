import pandas as pd

fund_master = pd.read_csv(
    "data/raw/fund_master.csv"
)

nav_history = pd.read_csv(
    "data/raw/nav_history.csv"
)

master_codes = set(
    fund_master["fund_master_id"]
)

nav_codes = set(
    nav_history["fund_master_id"]
)

missing = master_codes - nav_codes

print(
    "Missing Codes:",
    len(missing)
)

print(
    list(missing)[:20]
)