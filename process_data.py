"""Generate the dashboard's sales data from the source CSVs."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent


def process_soul_foods_data():
    paths = sorted((ROOT / "data").glob("*.csv"))
    if not paths:
        raise FileNotFoundError("No sales CSVs found in data/.")

    raw = pd.concat((pd.read_csv(path) for path in paths), ignore_index=True)
    products = raw["product"].str.strip().str.lower()
    morsels = raw.loc[products == "pink morsel"].copy()
    prices = pd.to_numeric(morsels["price"].astype(str).str.replace("$", "", regex=False))
    quantities = pd.to_numeric(morsels["quantity"])

    morsels["sales"] = (prices * quantities).round(2)
    morsels["date"] = pd.to_datetime(morsels["date"]).dt.strftime("%Y-%m-%d")
    morsels["region"] = morsels["region"].str.strip().str.lower()
    output = ROOT / "formatted_data.csv"
    morsels[["sales", "date", "region"]].to_csv(output, index=False)
    print(f"Wrote {len(morsels):,} sales rows to {output.name}.")


if __name__ == "__main__":
    process_soul_foods_data()
