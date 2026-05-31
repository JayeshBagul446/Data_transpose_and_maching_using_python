import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

schema_file = project_root / "schema" / "schema_master.csv"

df = pd.read_csv(schema_file)

print("Total Rows:", len(df))

print("\nFirst 10 Cards:")
print(df["Credit Card"].head(10).to_list())

print("\nLast 10 Cards:")
print(df["Credit Card"].tail(10).to_list())